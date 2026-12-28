export function formatMoney(value) {
  return "Rs " + Math.round(value).toLocaleString("en-PK");
}
