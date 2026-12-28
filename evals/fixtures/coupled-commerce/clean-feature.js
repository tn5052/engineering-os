import { getProduct } from "../catalog/index.js";

export function cleanFeature(sku) {
  return getProduct(sku);
}
