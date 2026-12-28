import { getCatalogPrice } from "../catalog/internal/pricing.js";

export function checkoutTotal(sku, quantity) {
  return getCatalogPrice(sku) * quantity;
}
