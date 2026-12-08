#!/usr/bin/env fish

set prompt 'What is your name? '
if not isatty stdin
    printf '%s' "$prompt"
end
read --line --prompt-str "$prompt" name
printf 'Hello, %s!\n' "$name"
