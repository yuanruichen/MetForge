# Dataset contract and provenance

Copy the [dataset manifest template](../assets/dataset-manifest.yaml) or fill the equivalent fields in the project's provenance record. Establish the scientific variable and accepted source names, product and processing level or stream, grid and sampling, units, calendar, accumulation convention, expected volume, authentication requirements, license and citation before a substantial request. Record the required authentication mechanism without recording credentials.

## Validate the representative batch

- Check requested variables and actual units, dimension names and sizes, coordinate ordering, latitude direction and longitude convention.
- Check time coverage, cadence, calendar, gaps and duplicate times. Verify instantaneous versus accumulated quantities.
- Check pressure-level ordering or hybrid-coordinate metadata when relevant.
- Check fill values, missing-data fraction and plausible ranges. Inspect a sample plot or summary when it can expose a wrong product.

Record transport and scientific validation separately. Expand the request after the sample meets the stated checks. Stop the affected batch when coverage, decoding or integrity fails and record what would make it usable.

## Minimum reproducibility record

- Keep the retrieval script or exact request payload.
- Record dataset version and file names, not only a generic product label.
- Record server-side subsetting and all local transformations.
- Record checksums when files may move between systems or when the provider does not publish stable versioned paths.
- Record software/environment details when decoding depends on GRIB tables, calendars, or engine versions.

## Collection checks

Before concatenating files, compare variables, coordinates, encoding, calendars, and overlapping times. Use explicit combine logic when metadata differ; never drop conflicts merely to make concatenation succeed.

Bind validation to the actual product release and file set or processing record. When the product, conversion or coverage changes materially, repeat the affected checks and update the manifest. Record actual delivery and gaps against the expected request.
