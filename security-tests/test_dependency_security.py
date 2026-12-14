"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def declared(path, package):
    manifest = json.loads((ROOT / path).read_text(encoding="utf-8"))
    return [manifest[group][package] for group in
            ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies")
            if package in manifest.get(group, {})]


def locked(name, major):
    text = (ROOT / "pnpm-lock.yaml").read_text(encoding="utf-8")
    packages = text.split("\npackages:\n", 1)[1].split("\nsnapshots:\n", 1)[0]
    pattern = rf"^  '?{re.escape(name)}@({major}\.\d+\.\d+)'?:"
    return re.findall(pattern, packages, re.MULTILINE)


class DependencySecurity(unittest.TestCase):
    def test_apps_server_fastify_static(self):
        values = declared("apps/server/package.json", "@fastify/static")
        self.assertTrue(values, "Missing apps/server @fastify/static")
        for value in values:
            self.assertGreaterEqual(version(value), version("10.1.2"))

    def test_apps_server_fastify(self):
        values = declared("apps/server/package.json", "fastify")
        self.assertTrue(values, "Missing apps/server fastify")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.12.1"))

    def test_apps_server_vitest(self):
        values = declared("apps/server/package.json", "vitest")
        self.assertTrue(values, "Missing apps/server vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_apps_web_react_router_dom(self):
        values = declared("apps/web/package.json", "react-router-dom")
        self.assertTrue(values, "Missing apps/web react-router-dom")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.30.6"))

    def test_apps_web_postcss(self):
        values = declared("apps/web/package.json", "postcss")
        self.assertTrue(values, "Missing apps/web postcss")
        for value in values:
            self.assertGreaterEqual(version(value), version("8.5.23"))

    def test_apps_web_vitest(self):
        values = declared("apps/web/package.json", "vitest")
        self.assertTrue(values, "Missing apps/web vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_packages_connectors_vitest(self):
        values = declared("packages/connectors/package.json", "vitest")
        self.assertTrue(values, "Missing packages/connectors vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_packages_core_nanoid(self):
        values = declared("packages/core/package.json", "nanoid")
        self.assertTrue(values, "Missing packages/core nanoid")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.1.16"))

    def test_packages_core_vitest(self):
        values = declared("packages/core/package.json", "vitest")
        self.assertTrue(values, "Missing packages/core vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_packages_db_vitest(self):
        values = declared("packages/db/package.json", "vitest")
        self.assertTrue(values, "Missing packages/db vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_packages_llm_vitest(self):
        values = declared("packages/llm/package.json", "vitest")
        self.assertTrue(values, "Missing packages/llm vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_lock_fast_uri(self):
        values = locked("fast-uri", 3)
        self.assertTrue(values, "Missing lock fast-uri")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.1.9"))

    def test_lock_vitest(self):
        values = locked("vitest", 4)
        self.assertTrue(values, "Missing lock vitest")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.1.11"))

    def test_lock_react_router_dom(self):
        values = locked("react-router-dom", 6)
        self.assertTrue(values, "Missing lock react-router-dom")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.30.6"))

    def test_lock_fastify(self):
        values = locked("fastify", 5)
        self.assertTrue(values, "Missing lock fastify")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.12.1"))

    def test_lock_postcss(self):
        values = locked("postcss", 8)
        self.assertTrue(values, "Missing lock postcss")
        for value in values:
            self.assertGreaterEqual(version(value), version("8.5.23"))

    def test_lock_nanoid(self):
        values = locked("nanoid", 5)
        self.assertTrue(values, "Missing lock nanoid")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.1.16"))

    def test_lock_fastify_static(self):
        values = locked("@fastify/static", 10)
        self.assertTrue(values, "Missing lock @fastify/static")
        for value in values:
            self.assertGreaterEqual(version(value), version("10.1.2"))

    def test_resolved_ws_8(self):
        versions = locked("ws", 8)
        self.assertTrue(versions, "Missing ws 8.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("8.23.1"))

    def test_resolved_cross_spawn_7(self):
        versions = locked("cross-spawn", 7)
        self.assertTrue(versions, "Missing cross-spawn 7.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("7.1.2"))

    def test_resolved_source_map_js_1(self):
        versions = locked("source-map-js", 1)
        self.assertTrue(versions, "Missing source-map-js 1.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("1.2.4"))

    def test_resolved_fastify_busboy_3(self):
        versions = locked("@fastify/busboy", 3)
        self.assertTrue(versions, "Missing @fastify/busboy 3.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("3.2.7"))

    def test_resolved_postcss_selector_parser_6(self):
        versions = locked("postcss-selector-parser", 6)
        self.assertTrue(versions, "Missing postcss-selector-parser 6.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("6.1.6"))

    def test_resolved_brace_expansion_5(self):
        versions = locked("brace-expansion", 5)
        self.assertTrue(versions, "Missing brace-expansion 5.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("5.0.12"))

    def test_resolved_vitest_expect_4(self):
        versions = locked("@vitest/expect", 4)
        self.assertTrue(versions, "Missing @vitest/expect 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_mocker_4(self):
        versions = locked("@vitest/mocker", 4)
        self.assertTrue(versions, "Missing @vitest/mocker 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_pretty_format_4(self):
        versions = locked("@vitest/pretty-format", 4)
        self.assertTrue(versions, "Missing @vitest/pretty-format 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_runner_4(self):
        versions = locked("@vitest/runner", 4)
        self.assertTrue(versions, "Missing @vitest/runner 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_snapshot_4(self):
        versions = locked("@vitest/snapshot", 4)
        self.assertTrue(versions, "Missing @vitest/snapshot 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_spy_4(self):
        versions = locked("@vitest/spy", 4)
        self.assertTrue(versions, "Missing @vitest/spy 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_utils_4(self):
        versions = locked("@vitest/utils", 4)
        self.assertTrue(versions, "Missing @vitest/utils 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))

    def test_resolved_vitest_4(self):
        versions = locked("vitest", 4)
        self.assertTrue(versions, "Missing vitest 4.x")
        for resolved in versions:
            self.assertGreaterEqual(version(resolved), version("4.1.12"))


if __name__ == "__main__":
    unittest.main()
