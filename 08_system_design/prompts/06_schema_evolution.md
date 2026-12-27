# A source changes its schema
An upstream team renames a field and changes an amount from integer cents to a decimal, without telling you. How should the pipeline behave, and how do you prevent this?

## Model answer
- Bronze accepts the raw payload so nothing is lost.
- The bronze-to-silver step enforces an explicit schema and fails or quarantines, loudly, rather than writing NULLs.
- Additive fields can evolve automatically; renames, type changes and meaning changes need a new version.
- Rename: map both old and new names for a transition period. Unit change: the type check cannot see meaning, so add range and distribution checks.
- Prevention: a **data contract** owned by the producer, checked in their CI, with versioning and a deprecation window.
