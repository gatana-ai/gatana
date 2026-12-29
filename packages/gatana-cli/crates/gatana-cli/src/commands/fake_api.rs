//! Local test server that records request paths.

use serde_json::{Value, json};
use std::collections::HashMap;
use std::sync::{Arc, Mutex};
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use tokio::net::TcpListener;

pub struct FakeApi {
    pub client: gatana_api::Client,
    requests: Arc<Mutex<Vec<String>>>,
}

impl FakeApi {
    /// Unknown paths return HTTP 400.
    pub async fn start(responses: impl IntoIterator<Item = (&str, Value)>) -> Self {
        let responses: HashMap<String, Value> =
            responses.into_iter().map(|(path, body)| (path.to_string(), body)).collect();
        let listener = TcpListener::bind(("127.0.0.1", 0)).await.unwrap();
        let url = format!("http://{}", listener.local_addr().unwrap());
        let requests = Arc::new(Mutex::new(Vec::new()));
        let recorded_requests = requests.clone();
        tokio::spawn(async move {
            while let Ok((mut stream, _)) = listener.accept().await {
                let mut request = Vec::new();
                let mut chunk = [0; 1024];
                while !request.ends_with(b"\r\n\r\n") {
                    match stream.read(&mut chunk).await {
                        Ok(count) if count > 0 => request.extend_from_slice(&chunk[..count]),
                        _ => break,
                    }
                }
                let path = String::from_utf8_lossy(&request).split(' ').nth(1).unwrap_or_default().to_string();
                let (status, body) = match responses.get(&path) {
                    Some(body) => ("200 OK", body.to_string()),
                    None => ("400 Bad Request", json!({ "message": "No permission" }).to_string()),
                };
                recorded_requests.lock().unwrap().push(path);
                let headers =
                    format!("HTTP/1.1 {status}\r\ncontent-length: {}\r\nconnection: close\r\n\r\n", body.len());
                let _ = stream.write_all((headers + &body).as_bytes()).await;
            }
        });
        let http = reqwest::Client::builder().no_proxy().build().unwrap();
        Self { client: gatana_api::Client::new(http, &url, "gk_1_test").unwrap(), requests }
    }

    /// Return the request paths in sorted order.
    pub fn requests(&self) -> Vec<String> {
        let mut requests = self.requests.lock().unwrap().clone();
        requests.sort();
        requests
    }
}
