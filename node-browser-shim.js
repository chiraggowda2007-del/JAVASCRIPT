const promptSync = require("prompt-sync")({ sigint: true });

global.prompt = (message = "") => promptSync(String(message));
global.alert = (message = "") => console.log(message);
