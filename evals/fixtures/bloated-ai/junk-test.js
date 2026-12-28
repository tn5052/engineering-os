import { getUserName } from "./layers.js";

if (!getUserName({ name: "Umar" })) {
  throw new Error("missing");
}
console.log("ok");
