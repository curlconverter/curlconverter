// This file replaces Parser.ts when curlconverter is running in the browser.

import { Parser, Language } from "web-tree-sitter";

// NOTE: top-level await requires Safari 15+
// https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await#browser_compatibility
// Parser.init() will load a file called web-tree-sitter.wasm from the same directory/path as web-tree-sitter.js
await Parser.init();

const Bash = await Language.load(
  // will load this wasm file from the same directory as this Parser.js/webParser.js file
  new URL("tree-sitter-bash.wasm", import.meta.url),
);
const parser = new Parser();
parser.setLanguage(Bash);

export default parser;
export type { Parser };
