---
name: metforge-data
description: Acquire and prepare atmospheric, climate, and Earth-system datasets reproducibly. Use when the agent needs to find an authoritative dataset, choose among ERA5/CMIP/GPM/MERRA-2/NOAA or similar products, download or subset NetCDF/GRIB/Zarr data, write CDS/Earthdata/ESGF/OPeNDAP acquisition code, inspect coordinates and metadata, estimate request size, preserve raw inputs, or create a provenance manifest for later analysis. Also use for xarray/dask preprocessing when data acquisition and dataset integrity are central to the task.
license: MIT
metadata:
  author: yuanruichen
  version: "2026.12.22"
  tags: "atmospheric-science, climate-data, meteorology, xarray"
---

# MetForge Data

Obtain the smallest scientifically sufficient dataset, preserve the source product, and leave an auditable path from request to local files.

For a new scientific analysis, recover the discussed output plan, source verification and authorization before writing acquisition code, downloading even a sample or preprocessing. If missing, inspect metadata and online sources, explain how the proposed data would support each output, and wait for the researcher's agreement. Reuse authorization for unchanged requests within scope.

## Workflow

1. Recover the variable, use, and agreed sampling from the request or project record. Inspect existing files and reuse any that meet the contract.
2. Verify the provider's current product identifiers and API against official documentation. If a product choice changes the variable definition, period, or sample, explain the trade-off and involve the researcher in that choice.
3. Plan a restartable request. Subset at the server when scientifically safe, batch large requests by an appropriate dimension, and keep credentials outside scripts and manifests.
4. Validate a representative batch before scaling the request. Use lazy xarray/dask operations for large collections and reduce before materializing arrays.

## Required resources and outputs

| Current task | Read or use | Produce |
| --- | --- | --- |
| Choose a data product or access route | [Source selection](references/source-selection.md) and the provider's documentation | Versioned product and access route, coverage and scientific trade-offs. |
| Plan a download or preprocessing batch | [Dataset contract](references/dataset-contract.md) and [manifest template](assets/dataset-manifest.yaml) | Exact request or runnable script, expected volume and representative batch with acceptance checks. |
| Validate, reuse or deliver a collection | [Dataset contract and collection checks](references/dataset-contract.md) | Actual files, validation evidence, coverage or integrity gaps, and a manifest or equivalent record. |

## Execution mode and processing record

Before downloading or preprocessing, inspect the current machine, available memory/storage, data volume, network/access constraints, whether `sbatch`/Slurm is available, whether the session is already inside a Slurm job, and existing project conventions.

- Run metadata inspection, one-file validation, and small downloads directly when they fit safely in the current session.
- Use the site's scheduler for expensive multi-file preprocessing or long transformations. Use a transfer/data node rather than a compute node when site policy or network access requires it.
- Do not guess Slurm account, partition, walltime, modules, or storage paths. Infer them from existing project scripts/configuration or request the missing value.
- For submitted work, capture the job script, job ID, resources, environment activation, stdout/stderr paths, and terminal status.

After every completed download, preprocessing call, or batch stage, append a record to the project's existing log/provenance location. If none exists, use `output/logs/YYYYMMDD-HHMM-<task>.md`. Record source and inputs, software environment, direct/Slurm decision, commands or request payload, parameters, outputs, checksums when appropriate, validation, deviations, and status. Redact credentials, tokens, cookies, and signed URLs. If files cannot be written, return the same record explicitly in the response.

## File behavior

- Follow existing project paths. If none exist, use `data/raw/` for source files, `data/processed/` for derived products, and `data/manifests/` for request/provenance records.
- Never overwrite source data in place.
- Prefer scripts or request manifests over one-off opaque commands for non-trivial acquisitions.
- Keep output chunks and compression compatible with the dominant access pattern.
- Do not silently regrid, interpolate, convert calendars, or change units. Record every such transformation.

## Handoff

Return:

- files obtained or the exact executable request script
- source/product and stable documentation link
- contract fields and deviations
- sample validation results
- expected versus actual size
- any credentials, quota, or access blocker
- the next processing step only when requested
- processing record, including scheduler job IDs when used
