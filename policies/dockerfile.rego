package main

deny[msg] {
  input[i].Cmd == "from"
  val := input[i].Value[0]
  endswith(val, ":latest")
  msg := sprintf("Do not use ':latest' tag in FROM instruction: %s", [val])
}

deny[msg] {
  not any_user_instruction
  msg := "Dockerfile must include a non-root USER instruction"
}

any_user_instruction {
  input[i].Cmd == "user"
  input[i].Value[0] != "root"
}
