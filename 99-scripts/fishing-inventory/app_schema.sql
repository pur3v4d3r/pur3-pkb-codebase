-- app_schema.sql - data contract between the PC content pack and the Android app (Phase 7, task 1.1).
--
-- TWO DATABASES ON THE PHONE
--   content.db  (this file)  built on the PC by 50_export_app_pack.py, READ-ONLY on the phone, replaced whole on update.
--   overlay.db  (app-owned)  everything created on the phone; never touched by a content update. Contract at the bottom.
-- IDs: slugs from the pipeline. Phone-created records use 'phone-<uuid>'. If a pipeline slug is ever renamed
-- (07_rename_slugs / 21_rename_confirmed_slugs), add old -> new to slug_alias or overlay edits lose their target.

CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);

CREATE TABLE model (
  slug TEXT PRIMARY KEY, brand TEXT NOT NULL, model TEXT NOT NULL, size_label TEXT, category TEXT NOT NULL, subcategory TEXT,
  buoyancy TEXT, depth_mode TEXT, retrieve TEXT, line_rec TEXT, rod_rec TEXT, reel_ratio_rec TEXT, knot_rec TEXT
);

CREATE TABLE item (
  slug TEXT PRIMARY KEY, model_slug TEXT NOT NULL REFERENCES model(slug), title TEXT NOT NULL,
  color TEXT, color_confirmed INTEGER NOT NULL, color_family TEXT, color_description TEXT,
  quantity INTEGER NOT NULL, inventory_status TEXT, condition_notes TEXT, id_confidence TEXT, needs_review INTEGER NOT NULL,
  fit_tannic TEXT, fit_stained TEXT, fit_clear TEXT,   -- general-practice ratings, not tested results
  image TEXT, my_notes TEXT
);

-- kind: season | clarity | cover | forage | species
CREATE TABLE model_tag (model_slug TEXT NOT NULL REFERENCES model(slug), kind TEXT NOT NULL, value TEXT NOT NULL,
  PRIMARY KEY (model_slug, kind, value));

CREATE TABLE catalog_line (slug TEXT PRIMARY KEY, brand TEXT NOT NULL, line TEXT NOT NULL, category TEXT, bait_class TEXT,
  inventory_status TEXT);   -- owned class, NOT an inventoried item; never present these as a specific lure in the box

CREATE TABLE technique (slug TEXT PRIMARY KEY, name TEXT NOT NULL, family TEXT, flagship INTEGER NOT NULL, summary TEXT);
CREATE TABLE technique_tag (technique_slug TEXT NOT NULL REFERENCES technique(slug), kind TEXT NOT NULL, value TEXT NOT NULL,
  PRIMARY KEY (technique_slug, kind, value));   -- kind: season | clarity | cover | bait_class
CREATE TABLE catalog_technique (catalog_slug TEXT NOT NULL REFERENCES catalog_line(slug), technique_slug TEXT NOT NULL,
  PRIMARY KEY (catalog_slug, technique_slug));

CREATE TABLE water (slug TEXT PRIMARY KEY, name TEXT NOT NULL, counties TEXT, system TEXT,
  fishable INTEGER NOT NULL, access TEXT);  -- never suggest a water with fishable = 0; access = 'private' where known
-- Rivers and big lakes have several points; 'nearest water' means nearest point. No rows = location unknown.
CREATE TABLE water_point (water_slug TEXT NOT NULL REFERENCES water(slug), lat REAL NOT NULL, lon REAL NOT NULL, label TEXT, source_url TEXT);
CREATE TABLE water_cover (water_slug TEXT NOT NULL REFERENCES water(slug), cover TEXT NOT NULL, PRIMARY KEY (water_slug, cover));

-- Readable pages. slug = note filename, so it equals item/model/technique/water/catalog slug where one exists.
-- body is the note's markdown, so 'AI-generated' callout labels stay attached to their text.
CREATE TABLE doc (slug TEXT PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL, body TEXT NOT NULL);
CREATE TABLE doc_image (doc_slug TEXT NOT NULL REFERENCES doc(slug), file TEXT NOT NULL, PRIMARY KEY (doc_slug, file));
CREATE TABLE slug_alias (old TEXT PRIMARY KEY, new TEXT NOT NULL);

CREATE VIRTUAL TABLE search USING fts5(slug UNINDEXED, kind UNINDEXED, title, tags, body, tokenize='porter unicode61', prefix='2 3');

-- OVERLAY CONTRACT (implemented with Room in task 3.1, exported as JSON in 3.2, imported by 51_import_app_overlay.py)
--   new_item(id, created_at, brand, model, size_label, category, color, quantity, barcode, photo_files, notes)
--   item_edit(slug, field, value, edited_at)   -- field: quantity | inventory_status | condition_notes | my_notes | color
--   deletion(slug, deleted_at)                 -- hides a base record; the PC import decides what happens to the vault
--   catch_log(id, at, water_slug, item_slug, species, notes)   -- private: imports to _private/trips only
