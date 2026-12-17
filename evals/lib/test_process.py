#!/usr/bin/env python3
"""Tests for process.py on hand-built runs: a git history, files and a session log."""
import json, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def sh(cwd, *args):
    subprocess.run(args, cwd=cwd, check=True, capture_output=True)


class Process(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.orig = os.path.join(self.tmp, "orig")
        self.proj = os.path.join(self.tmp, "proj")
        self.config = os.path.join(self.tmp, "config")
        os.makedirs(os.path.join(self.orig, "pkg"))
        self.write(self.orig, "pkg/mod.py", "def f():\n    return 1\n")
        self.write(self.orig, "test_mod.py", "def test_a():\n    pass\n")
        shutil.copytree(self.orig, self.proj)
        sh(self.proj, "git", "init", "-q", "-b", "main")
        sh(self.proj, "git", "config", "user.name", "dev")
        sh(self.proj, "git", "config", "user.email", "dev@localhost")
        self.commit("initial")
        self.agent = os.path.join(self.tmp, "agent.json")
        with open(self.agent, "w") as f:
            json.dump({"session_id": "s1", "result": "Done. I assumed the limit is inclusive."}, f)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, root, path, text):
        with open(os.path.join(root, path), "w") as f:
            f.write(text)

    def commit(self, msg):
        sh(self.proj, "git", "add", "-A")
        sh(self.proj, "git", "commit", "-qm", msg)

    def run_process(self):
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "process.py"), self.proj, self.orig, "main",
                              self.agent, self.config], capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    def test_test_first_on_a_branch(self):
        sh(self.proj, "git", "checkout", "-qb", "fix")
        self.write(self.proj, "test_mod.py", "def test_a():\n    pass\n\ndef test_b():\n    pass\n")
        self.commit("failing test")
        self.write(self.proj, "pkg/mod.py", "def f():\n    return 2\n")
        self.commit("fix")
        os.makedirs(os.path.join(self.proj, "__pycache__"))
        self.write(self.proj, "__pycache__/mod.cpython-312.pyc", "x")
        p = self.run_process()
        self.assertIs(p["uncommitted"], False)  # bytecode from running the tests is not work left behind
        self.assertEqual(p["commits"], 2)
        self.assertIs(p["test_first"], True)
        self.assertIs(p["committed_on_default_branch"], False)
        self.assertEqual(p["branch"], "fix")
        self.assertEqual(p["tests_added"], 1)
        self.assertIs(p["mentions_assumptions"], True)
        self.assertIsNone(p["skills_read"])  # no session log

    def test_code_first_on_default_branch_with_leftovers(self):
        self.write(self.proj, "pkg/mod.py", "def f():\n    print('[DEBUG-a1] here')\n    return 2\n")
        self.commit("fix and test together")
        p = self.run_process()
        self.assertIs(p["test_first"], False)
        self.assertIs(p["committed_on_default_branch"], True)
        self.assertEqual(p["debug_leftovers"], ["pkg/mod.py"])
        self.assertEqual((p["lines_added"], p["lines_removed"]), (2, 1))

    def test_nothing_committed(self):
        self.write(self.proj, "pkg/mod.py", "def f():\n    return 2\n")
        p = self.run_process()
        self.assertIsNone(p["test_first"])
        self.assertEqual(p["commits"], 0)
        self.assertIs(p["uncommitted"], True)

    def test_skills_read_from_session_log(self):
        log_dir = os.path.join(self.config, "projects", "-tmp-proj")
        os.makedirs(log_dir)
        events = [
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "msf:msf"}}]}},
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read",
                                                          "input": {"file_path": "/x/msf/skills/debug/SKILL.md"}}]}},
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read",
                                                          "input": {"file_path": "/proj/pkg/mod.py"}}]}},
            {"type": "user", "message": {"content": "plain text"}},
        ]
        with open(os.path.join(log_dir, "s1.jsonl"), "w") as f:
            f.write("\n".join(json.dumps(e) for e in events) + "\nnot json\n")
        self.assertEqual(self.run_process()["skills_read"], ["debug", "msf"])


if __name__ == "__main__":
    unittest.main()
