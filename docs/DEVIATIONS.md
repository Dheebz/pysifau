# Deviations from the specification

Places where the Python names differ from what the specification alone would suggest. The
XML and JSON names never change.

## `SIF_RefId` types are named after their owner

| Object | Element | Python class |
|---|---|---|
| `Identity` | `SIF_RefId` | `IdentitySifRefId` |
| `EquipmentInfo` | `SIF_RefId` | `EquipmentInfoSifRefId` |

**Why:** Both objects define a type inside their `SIF_RefId` element, and the two types are
different. They cannot share one class name.

**What changed:** The `Identity` class was called `SifRefId` until `EquipmentInfo` was
added. It was renamed before the first release. The field is still `sif_ref_id` on both.

**Rule:** A type defined inside an element takes the element's name. If any other type in
the schema would have the same name, the owner's name goes first. The generator checks the
whole schema, not only the objects it generates, so adding an object does not rename a
class. A new version of the specification still could.
