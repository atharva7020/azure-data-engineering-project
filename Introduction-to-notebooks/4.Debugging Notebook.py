# Databricks notebook source
item_price=120.00
tax_rate=20
discount=10.00
tax=item_price*(tax_rate/100)
item_price_with_tax=item_price+tax
final_price=item_price_with_tax-discount
print(f"final price:{final_price:.2f}")