export function formatPrice(value) {
  return "Rs " + Math.round(value).toLocaleString("en-PK");
}
