//! Where skills are installed: preset agent folders or any directory.

use anyhow::{Context, Result};
use std::collections::HashSet;
use std::path::{Path, PathBuf};

pub struct Preset {
    pub name: &'static str,
    pub dir: &'static str,
    pub readers: &'static str,
}

/// Where the agent frameworks look for user-level skills.
pub const PRESETS: [Preset; 3] = [
    Preset { name: "claude", dir: "~/.claude/skills", readers: "Claude Code" },
    Preset {
        name: "agents",
        dir: "~/.agents/skills",
        readers: "Codex, Grok Build (Cursor), OpenClaw, Gemini CLI, OpenCode, Copilot CLI, Goose, Amp, Cline",
    },
    Preset { name: "hermes", dir: "~/.hermes/skills", readers: "Hermes Agent" },
];

/// Session hooks sync these folders. Keep installed skills in the sync list.
fn default_targets(home: &Path) -> Vec<String> {
    let claude = home.join(".claude").exists().then_some("claude");
    claude.into_iter().chain(["agents"]).map(str::to_string).collect()
}

pub fn preset(name: &str) -> Option<&'static Preset> {
    PRESETS.iter().find(|preset| preset.name == name)
}

pub fn home() -> PathBuf {
    std::env::home_dir().unwrap_or_default()
}

pub fn expand_home(path: &str, home: &Path) -> PathBuf {
    if path == "~" {
        return home.to_path_buf();
    }
    if let Some(rest) = path.strip_prefix("~/") {
        return home.join(rest);
    }
    std::path::absolute(path).unwrap_or_else(|_| PathBuf::from(path))
}

/// Presets become their directory; anything else is a path. No arguments: the default targets.
pub fn resolve_targets(args: &[String], home: &Path) -> Vec<PathBuf> {
    let names = if args.is_empty() { default_targets(home) } else { args.to_vec() };
    names.iter().map(|name| expand_home(preset(name).map(|preset| preset.dir).unwrap_or(name), home)).collect()
}

/// Create missing symlink targets from the root down so each parent exists before we use it.
fn create_target_dir(dir: &Path) -> std::io::Result<()> {
    let mut ancestors: Vec<&Path> = dir.ancestors().collect();
    ancestors.reverse();
    for ancestor in ancestors {
        if let (Ok(target), Some(parent)) = (std::fs::read_link(ancestor), ancestor.parent()) {
            std::fs::create_dir_all(parent.join(target))?;
        }
    }
    std::fs::create_dir_all(dir)
}

/// Creates the directories, except in a dry run, and collapses aliases: `~/.agents/skills` is often a
/// symlink to `~/.claude/skills`, and syncing the same folder twice would make the second pass see
/// the first pass's folders as foreign.
pub fn prepare_targets(dirs: &[PathBuf], dry_run: bool) -> Result<Vec<PathBuf>> {
    let mut seen = HashSet::new();
    let mut result = Vec::new();
    for dir in dirs {
        if !dry_run {
            create_target_dir(dir).with_context(|| format!("could not create {}", dir.display()))?;
        }
        let real = if dry_run && !dir.exists() { dir.clone() } else { std::fs::canonicalize(dir)? };
        if seen.insert(real.clone()) {
            result.push(real);
        }
    }
    Ok(result)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn presets_and_paths_resolve() {
        let home = Path::new("/home/me");
        assert_eq!(resolve_targets(&["hermes".into()], home), vec![PathBuf::from("/home/me/.hermes/skills")]);
        assert_eq!(resolve_targets(&["~/x".into()], home), vec![PathBuf::from("/home/me/x")]);
        assert_eq!(resolve_targets(&["/abs".into()], home), vec![PathBuf::from("/abs")]);
    }

    #[test]
    fn default_targets_include_claude_only_if_detected() {
        let base = tempfile::tempdir().unwrap();
        let home = base.path();
        std::fs::create_dir(home.join(".hermes")).unwrap();
        assert_eq!(resolve_targets(&[], home), [home.join(".agents/skills")]);
        std::fs::create_dir(home.join(".claude")).unwrap();
        assert_eq!(resolve_targets(&[], home), [home.join(".claude/skills"), home.join(".agents/skills")]);
    }

    #[cfg(unix)]
    #[test]
    fn prepare_targets_creates_directories_and_collapses_symlinked_aliases() {
        let base = tempfile::tempdir().unwrap();
        let real = base.path().join("real");
        let alias = base.path().join("alias");
        std::fs::create_dir(&real).unwrap();
        std::os::unix::fs::symlink(&real, &alias).unwrap();
        let dirs = prepare_targets(&[alias, real, base.path().join("new")], false).unwrap();
        assert_eq!(dirs.len(), 2);
        assert!(base.path().join("new").exists());
    }

    #[cfg(unix)]
    #[test]
    fn prepare_targets_creates_missing_symlink_targets() {
        for (link, target) in [(".agents/skills", "../.claude/skills"), (".agents", ".claude")] {
            let base = tempfile::tempdir().unwrap();
            let home = std::fs::canonicalize(base.path()).unwrap();
            std::fs::create_dir_all(home.join(link).parent().unwrap()).unwrap();
            std::os::unix::fs::symlink(target, home.join(link)).unwrap();
            let agents = [home.join(".agents/skills")];
            prepare_targets(&agents, true).unwrap();
            assert!(!home.join(".claude").exists(), "{link}");
            assert_eq!(prepare_targets(&agents, false).unwrap(), [home.join(".claude/skills")], "{link}");
        }
    }

    #[test]
    fn prepare_targets_reports_the_path_on_failure() {
        let file = tempfile::NamedTempFile::new().unwrap();
        let dir = file.path().join("skills");
        let error = prepare_targets(std::slice::from_ref(&dir), false).unwrap_err();
        assert!(format!("{error:#}").contains(&dir.display().to_string()), "{error:#}");
    }
}
