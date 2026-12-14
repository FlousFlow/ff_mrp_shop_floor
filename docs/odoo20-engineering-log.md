# Odoo 20 Engineering Log

## 2026-12-14 — Port from 19.0 to 20.0

- **Module:** `ff_mrp_shop_floor` `20.0.0.0.0`
- **Evidence inspected:** Odoo 20 source at `/Users/mohamedgamal/Desktop/odoo20`, the module manifest, Shop Floor action XML, Apps description, and the native `mrp.workorder` views and model fields.
- **Decision:** keep the module as a small native extension. Its action still opens Odoo's standard `mrp.workorder` list/kanban/form workflow; the Odoo 20 external IDs and `production_state` domain were verified in the local `mrp` addon.
- **Boundaries:** this addon does not implement Enterprise's proprietary OWL operator panel and does not replace the separate employee-productivity addon. Real operator hardware and production-scale workload were not tested.
- **Verification:** static manifest/XML/release checks passed. Runtime install and upgrade both completed successfully on disposable database `ff_mrp_shop_floor_o20_20261214` using the local Odoo 20 runtime. Shell validation confirmed the module is installed and its action targets `mrp.workorder` with `list,kanban,form` modes and the expected open-workorder domain.
