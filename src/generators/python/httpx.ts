import { parse } from "../../parse.ts";
import type { Request, Warnings } from "../../parse.ts";

import { _toPython, supportedArgs } from "./python.ts";

// The same curl arguments are understood as for the Requests generator.
// A few of them (NTLM, Negotiate and AWS SigV4 authentication, for which
// HTTPX has no equivalent of the Requests third-party packages) are only
// listed so that they produce a specific warning instead of a generic
// "not a supported option" one, like --http2 does for Requests.
export { supportedArgs };

export function _toPythonHttpx(
  requests: Request[],
  warnings: Warnings = [],
): string {
  return _toPython(requests, warnings, "httpx");
}

export function toPythonHttpxWarn(
  curlCommand: string | string[],
  warnings: Warnings = [],
): [string, Warnings] {
  const requests = parse(curlCommand, supportedArgs, warnings);
  const python = _toPythonHttpx(requests, warnings);
  return [python, warnings];
}

export function toPythonHttpx(curlCommand: string | string[]): string {
  return toPythonHttpxWarn(curlCommand)[0];
}
