//! Test default skill folders with a temporary home and a local server.

use std::io::{BufRead, BufReader, Write};
use std::net::TcpListener;
use std::path::Path;
use std::process::Command;

fn serve_no_skills() -> String {
    const COLLECTIONS: &str = r#"{"collections":[{"id":"skcl_1","name":"release","description":"","createdAt":"","updatedAt":"","createdByUserId":"","createdByUserEmail":"","createdByUserName":"","maintainerTeamIds":[],"maintainerUserIds":[],"sharedWithTeamIds":[],"sharedWithUserIds":[],"skillCount":0,"visibility":"private"}]}"#;

    let listener = TcpListener::bind("127.0.0.1:0").unwrap();
    let url = format!("http://{}", listener.local_addr().unwrap());
    std::thread::spawn(move || {
        for stream in listener.incoming() {
            let mut stream = stream.unwrap();
            let head = BufReader::new(&stream).lines().map_while(Result::ok).take_while(|line| !line.is_empty());
            let path = head.collect::<Vec<_>>()[0].split(' ').nth(1).unwrap().to_string();
            let (status, body) = match path.as_str() {
                "/api/v1/skills" => ("200 OK", r#"{"skills":[]}"#),
                "/api/v1/skill-collections" => ("200 OK", COLLECTIONS),
                _ => ("404 Not Found", "{}"),
            };
            write!(
                stream,
                "HTTP/1.1 {status}\r\ncontent-type: application/json\r\ncontent-length: {}\r\nconnection: close\r\n\r\n{body}",
                body.len()
            )
            .unwrap();
        }
    });
    url
}

fn skills(url: &str, home: &Path, args: &[&str]) -> String {
    let output = Command::new(env!("CARGO_BIN_EXE_gatana"))
        .arg("skills")
        .args(args)
        .env_clear()
        .env("HOME", home)
        .env("GATANA_API_KEY", "gk_test")
        .env("GATANA_ORG_ID", "acme")
        .env("GATANA_BASE_URL", url)
        .output()
        .unwrap();
    assert!(output.status.success(), "{}", String::from_utf8_lossy(&output.stderr));
    String::from_utf8(output.stdout).unwrap()
}

fn folders(home: &Path) -> Vec<String> {
    let mut names: Vec<String> =
        std::fs::read_dir(home).unwrap().map(|entry| entry.unwrap().file_name().into_string().unwrap()).collect();
    names.sort();
    names
}

#[test]
fn no_agents_creates_only_shared_folder_without_hooks() {
    let (url, home) = (serve_no_skills(), tempfile::tempdir().unwrap());
    for command in ["install", "sync"] {
        skills(&url, home.path(), &[command, "--dry-run"]);
        assert!(folders(home.path()).is_empty(), "{command} --dry-run");
    }
    let report = skills(&url, home.path(), &["install"]);
    assert!(!report.contains("hook"), "{report}");
    skills(&url, home.path(), &["sync", "--quiet"]);
    assert_eq!(folders(home.path()), [".agents"]);
}

#[test]
fn explicit_target_installs_hook_even_if_agent_is_missing() {
    for (target, agent) in [("claude", "claude"), ("hermes", "hermes"), ("~/.codex/skills", "codex")] {
        let (url, home) = (serve_no_skills(), tempfile::tempdir().unwrap());
        skills(&url, home.path(), &["install", target, "--dry-run"]);
        assert!(folders(home.path()).is_empty(), "{agent}");
        let report = skills(&url, home.path(), &["install", target]);
        assert!(report.contains(&format!("hook installed for {agent}")), "{report}");
        assert_eq!(folders(home.path()), [format!(".{agent}")]);
    }
}

#[test]
fn only_full_install_includes_hermes() {
    let (url, home) = (serve_no_skills(), tempfile::tempdir().unwrap());
    let is_synced = |folder: &str| home.path().join(folder).join("skills/.gatana-skills.json").exists();
    for folder in [".claude", ".hermes"] {
        std::fs::create_dir(home.path().join(folder)).unwrap();
    }
    skills(&url, home.path(), &["sync", "--quiet"]);
    skills(&url, home.path(), &["install", "release"]);
    skills(&url, home.path(), &["install", "--force"]);
    skills(&url, home.path(), &["install", "--reset"]);
    assert_eq!([".claude", ".agents", ".hermes"].map(is_synced), [true, true, false]);
    skills(&url, home.path(), &["install"]);
    assert!(is_synced(".hermes"));
}

#[test]
fn install_skips_other_org_hermes_skills_but_adds_hooks() {
    let (url, home) = (serve_no_skills(), tempfile::tempdir().unwrap());
    let manifest = home.path().join(".hermes/skills/.gatana-skills.json");
    skills(&serve_no_skills(), home.path(), &["install", "hermes", "--no-hooks"]);
    let before = std::fs::read(&manifest).unwrap();
    let report = skills(&url, home.path(), &["install"]);
    assert!(report.contains("hook installed for hermes"), "{report}");
    assert_eq!(std::fs::read(&manifest).unwrap(), before);
}

#[test]
fn push_excludes_hermes_by_default() {
    let (url, home) = (serve_no_skills(), tempfile::tempdir().unwrap());
    let write = |folder: &str, name: &str| {
        let dir = home.path().join(folder).join("skills").join(name);
        std::fs::create_dir_all(&dir).unwrap();
        std::fs::write(dir.join("SKILL.md"), format!("---\nname: {name}\ndescription: x\n---\n\nbody\n")).unwrap();
    };
    write(".agents", "shared");
    write(".hermes", "private");
    let report = skills(&url, home.path(), &["push", "--dry-run"]);
    assert!(report.contains("shared") && !report.contains("private"), "{report}");
}
