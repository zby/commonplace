# Workflow state

Use this collection to inspect or continue a workflow; see the [collection contract](./COLLECTION.md) for ownership and cleanup. Citable reports belong in the [reports collection](../reports/README.md).

Search `data/current/<workflow>/` for new runs. The main repository ignores `data/`; a clean clone need not contain it. When the separate state checkout is present, siblings of `current/` hold historical records. They retain their original paths in the text and are not resumable runs.

## The public state repository

`data/` is a separate checkout of the public repository [zby/commonplace-state](https://github.com/zby/commonplace-state). It is not a submodule. Its own README says what each directory holds and what deleting it would lose.

Commit and push it by hand. **Before every push, check what will become public.** Look for credentials, personal data, and text copied from sources whose licence doesn't allow it. Logs of whole tool results are the likeliest place for a leak. Deleting a file later doesn't remove it from Git history. The [checks made before the first publication](https://github.com/zby/commonplace/blob/4d45642bf90a0414b6bef78b890343999d38b853/kb/work/public-state-repository/pre-publication-checks.md) give the search patterns and explain the false positives found then.
