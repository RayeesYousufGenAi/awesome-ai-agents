"use strict";
const input = document.querySelector("#sample");
const mode = document.querySelector("#demo");
const output = document.querySelector("#output");
document.querySelector("#run").addEventListener("click", () => {
  const value = input.value.trim();
  if (!value) { output.textContent = "Enter some text first."; return; }
  if (mode.value === "email") {
    output.textContent = "Subject: Follow-up\n\nHello,\n\n" + value + "\n\nBest regards";
  } else {
    output.textContent = "Words: " + value.split(/\s+/u).length + "\nCharacters: " + Array.from(value).length;
  }
});
