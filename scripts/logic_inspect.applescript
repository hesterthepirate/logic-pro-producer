-- logic_inspect.applescript
-- Minor helper. Logic Pro 10.7.4 exposes very little via AppleScript.
-- This script does only what is reliable:
--   1. Confirms Logic Pro is running.
--   2. Returns the frontmost document name (project name) if available.
--   3. Returns a coarse list of open windows (used to validate plugin UI focus).
--
-- This is intentionally minimal. Real Logic control will come from the future MCP control plane.
-- Do NOT extend this script to attempt mixer reads, automation reads, or plugin parameter reads.
-- Logic does not expose those. Attempting will produce brittle, unreliable behavior.
--
-- Usage:
--   osascript logic_inspect.applescript
--
-- Output: JSON-ish text.

on run
	set result_lines to {}

	tell application "System Events"
		set isRunning to (exists (processes where name is "Logic Pro"))
	end tell

	if not isRunning then
		return "{\"logic_running\": false}"
	end if

	set docName to "unknown"
	try
		tell application "Logic Pro"
			if (count of documents) > 0 then
				set docName to name of front document
			end if
		end tell
	end try

	set windowTitles to {}
	tell application "System Events"
		tell process "Logic Pro"
			try
				set winList to (every window)
				repeat with w in winList
					try
						set t to title of w
						if t is not missing value then
							set end of windowTitles to t
						end if
					end try
				end repeat
			end try
		end tell
	end tell

	set jsonOut to "{\"logic_running\": true, \"project\": \"" & docName & "\", \"windows\": ["
	set first to true
	repeat with t in windowTitles
		if first then
			set jsonOut to jsonOut & "\"" & t & "\""
			set first to false
		else
			set jsonOut to jsonOut & ", \"" & t & "\""
		end if
	end repeat
	set jsonOut to jsonOut & "]}"

	return jsonOut
end run
