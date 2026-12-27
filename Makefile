.PHONY: render mosaic validate

render:
	@python scripts/render_assets.py

mosaic:
	@python scripts/mosaic_source.py

validate:
	@python scripts/validate.py