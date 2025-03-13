local file = io.open("sha256.lua", "r")
local f = file:read("a")
local func, err = load(f)
func()

print(sha256("hello world"))