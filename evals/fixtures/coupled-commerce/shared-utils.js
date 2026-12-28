import { checkoutTotal } from "../features/checkout/index.js";

export function formatCheckout(sku) {
  return checkoutTotal(sku, 1);
}
