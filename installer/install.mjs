#!/usr/bin/env node
// Installs the Ultimate UI UX skill. Works on macOS, Linux and Windows.
// npx github:AdityaOops/Ultimate-UI-UX [--project] [--claude | --agents] [--uninstall]
import { cpSync, existsSync, mkdirSync, readFileSync, renameSync, rmSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const NAME = 'ultimate-ui-ux';
const source = join(dirname(fileURLToPath(import.meta.url)), '..', 'skills', NAME);
const args = process.argv.slice(2);
const known = ['--project', '--claude', '--agents', '--uninstall', '--help', '-h'];
const bad = args.find((a) => !known.includes(a));
if (bad || args.includes('--help') || args.includes('-h')) {
  if (bad) console.error(`Unknown option: ${bad}\n`);
  console.log(`Usage: npx github:AdityaOops/Ultimate-UI-UX [options]

  (no options)   install for every project, for Claude Code, Codex, Antigravity and others
  --project      install into the current folder instead of your home folder
  --claude       Claude Code only
  --agents       .agents/skills only (Codex, Antigravity, Cursor, Gemini CLI and others)
  --uninstall    remove it`);
  process.exit(bad ? 2 : 0);
}

const base = args.includes('--project') ? process.cwd() : homedir();
const both = args.includes('--claude') === args.includes('--agents');
const targets = [];
if (both || args.includes('--claude')) targets.push(['Claude Code', join(base, '.claude', 'skills', NAME)]);
if (both || args.includes('--agents')) targets.push(['Codex, Antigravity, Cursor and others', join(base, '.agents', 'skills', NAME)]);

// Only ever replace or remove a folder that is this skill.
const isOurs = (dir) => {
  try { return /^name:\s*ultimate-ui-ux\s*$/m.test(readFileSync(join(dir, 'SKILL.md'), 'utf8')); } catch { return false; }
};

let failed = false;
for (const [label, dir] of targets) {
  if (existsSync(dir) && !isOurs(dir)) {
    console.error(`Skipped ${dir}: something else is already there. Move it and run this again.`);
    failed = true;
    continue;
  }
  if (args.includes('--uninstall')) {
    const had = existsSync(dir);
    rmSync(dir, { recursive: true, force: true, maxRetries: 5 });
    console.log(had ? `Removed ${dir}` : `Not installed at ${dir}`);
    continue;
  }
  if (resolve(source) === resolve(dir)) continue;
  const temp = `${dir}.new`;
  mkdirSync(dirname(dir), { recursive: true });
  rmSync(temp, { recursive: true, force: true });
  cpSync(source, temp, { recursive: true });
  rmSync(dir, { recursive: true, force: true, maxRetries: 5 });
  try {
    renameSync(temp, dir);
  } catch {
    // Windows can hold a fresh folder open for a moment, for example during a virus scan.
    cpSync(temp, dir, { recursive: true });
    rmSync(temp, { recursive: true, force: true });
  }
  console.log(`Installed for ${label}: ${dir}`);
}
if (!failed && !args.includes('--uninstall')) {
  console.log('\nStart a new session and ask: "Use ultimate-ui-ux to design a landing page for ..."');
}
process.exit(failed ? 1 : 0);
