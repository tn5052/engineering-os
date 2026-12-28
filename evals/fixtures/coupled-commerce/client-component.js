"use client";
import { db } from "../server/db.js";

export function ProductCard() {
  return db.products.length;
}
