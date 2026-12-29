//! What each command does.

mod accounts;
mod alerts;
mod audit_logs;
mod config;
mod create_server;
#[cfg(test)]
mod fake_api;
mod install;
mod org;
mod profiles;
mod resolve;
mod resources;
mod server_access;
mod servers;
mod signup;
mod skills;
mod teams;
mod tools;
mod upgrade;

use crate::cli::{Cli, Command};
use crate::context::Context;
use anyhow::Result;
use serde_json::Value;

/// An error that was already reported: the process exits with 1 and prints nothing more.
#[derive(Debug)]
pub struct Silent;

impl std::fmt::Display for Silent {
    fn fmt(&self, _: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        Ok(())
    }
}

impl std::error::Error for Silent {}

pub async fn run(cli: Cli) -> Result<()> {
    let context = Context::new()?;
    let result = match cli.command {
        Command::Get { resource } => resources::get(&context, resource).await,
        Command::Describe { resource } => resources::describe(&context, resource).await,
        Command::Create { resource } => resources::create(&context, resource).await,
        Command::Delete { resource } => resources::delete(&context, resource).await,
        Command::Patch { resource } => resources::patch(&context, resource).await,
        Command::Tools(args) => tools::run(&context, args).await,
        Command::Deployment { command } => servers::deployment(&context, command).await,
        Command::Creds(args) => servers::effective_credentials(&context, args).await,
        Command::Faas { command } => servers::faas(&context, command).await,
        Command::Sandbox { command } => servers::sandbox(&context, command).await,
        Command::Server { command } => server_access::run(&context, command).await,
        Command::Team { command } => teams::run(&context, command).await,
        Command::Profile { command } => profiles::run(&context, command).await,
        Command::Alert { command } => alerts::run(&context, command).await,
        Command::Channel { command } => alerts::run_channel(&context, command).await,
        Command::Skills { command } => skills::run(&context, command).await,
        Command::Config { command } => config::run(&context, command).await,
        Command::AuthInfo => config::auth_info(&context).await,
        Command::Signup(args) => signup::run(&context, args).await,
        Command::Schema { command } => config::schema(&context, command).await,
        Command::Upgrade(args) => upgrade::run(&context, args).await,
        // It signs in by itself when the saved credentials do not work.
        Command::Install(args) => return install::run(context, args).await,
    };
    result.map_err(|error| context.explain_unauthorized(error))
}

/// Print partial results before calling this function.
pub(crate) fn report_errors(errors: &[String]) -> Result<()> {
    for error in errors {
        crate::output::error(error);
    }
    if errors.is_empty() { Ok(()) } else { Err(Silent.into()) }
}

/// A string at a JSON pointer, for the few fields read from responses kept raw.
pub(crate) fn text_at<'a>(value: &'a Value, pointer: &str) -> Option<&'a str> {
    value.pointer(pointer).and_then(Value::as_str)
}

/// The array under `key`, or none: a list response such as `{ "users": [...] }`.
pub(crate) fn array_at(value: &Value, key: &str) -> Vec<Value> {
    value.get(key).and_then(Value::as_array).cloned().unwrap_or_default()
}

/// What a secret shows as unless `--show-secrets` is given.
pub(crate) const MASK: &str = "********";
