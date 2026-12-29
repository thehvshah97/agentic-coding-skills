# Diagram Schema & Notation Reference

Reference contract for the `uml-class-studio` skill and web application.

## 1. Mermaid Notation

### Standard Relationships

| Relationship | Mermaid Syntax | Meaning |
| --- | --- | --- |
| Inheritance (`extends`) | `Parent <|-- Child` | Class or interface extends a parent |
| Realization (`implements`) | `Interface <|.. Concrete` | Class implements an interface |
| Composition | `Whole *-- Part : label` | Strong ownership (created/destroyed with whole) |
| Aggregation | `Whole o-- Part : label` | Weak whole–part reference (shared/injected) |
| Association | `Source --> Target : label` | Uses or holds a reference |

### Change-Diff Annotations (Mode B)

For small or medium changes, annotate changed types directly in a single `classDiagram`:

```mermaid
classDiagram
    class PaymentGateway {
        <<interface>>
        +charge(amount: number) Result
    }
    class StripeGateway {
        <<new>>
        +charge(amount: number) Result
    }
    class OrderService {
        <<modified>>
        -gateway: PaymentGateway
        +checkout(order: Order) void
    }
    class LegacyCardClient {
        <<removed>>
        +postCharge(card: string) boolean
    }

    PaymentGateway <|.. StripeGateway
    OrderService o-- PaymentGateway : uses
```

Use a short legend right under the diagram when combining `<<new>>`, `<<modified>>`, and `<<removed>>` with `<<interface>>` or `<<abstract>>`. For major structural refactors, prefer two blocks labeled **Before** and **After**.

## 2. JSON Format (`version: 1`)

Compatible with the `uml-class-studio` web app (**File → Import JSON / Legacy CSV**):

```json
{
  "version": 1,
  "classes": [
    {
      "id": "cls_order",
      "name": "Order",
      "stereotype": "class",
      "x": 360,
      "y": 340,
      "attributes": [
        { "id": "attr_1", "visibility": "-", "name": "status", "type": "String" }
      ],
      "methods": [
        {
          "id": "mtd_1",
          "visibility": "+",
          "name": "checkout",
          "parameters": "",
          "returnType": "void"
        }
      ]
    }
  ],
  "relationships": [
    {
      "id": "rel_1",
      "type": "composition",
      "sourceId": "cls_order",
      "targetId": "cls_line_item",
      "label": "items",
      "sourceMultiplicity": "1",
      "targetMultiplicity": "1..*"
    }
  ]
}
```

### Allowed Enum Values

- `stereotype`: `class` | `abstract` | `interface`
- `visibility`: `+` (`public`) | `-` (`private`) | `#` (`protected`) | `~` (package-private / default)
- `relationship.type`: `association` | `inheritance` | `composition` | `aggregation`

## 3. Legacy CSV Format

Supported for backward-compatible import/export:

```text
Classes
Order,360,340
OrderItem,160,540
Customer,580,540
Relationships
Order,OrderItem,Composition
Order,Customer,Association
```

Notes:
- Coordinates are numeric `(x, y)` box centers.
- Relationship types are matched case-insensitively.
- Attributes, methods, stereotypes, labels, and multiplicities are omitted in legacy CSV; prefer JSON for full fidelity.

## 4. Relationship-to-Code Mapping

| Relationship | UML Marker | Java Output (on `source`) | TypeScript Output (on `source`) |
| --- | --- | --- | --- |
| `inheritance` (class → class/abstract) | Hollow triangle at target | `extends Target` | `extends Target` |
| `inheritance` (class → interface) | Hollow triangle at target | `implements Target` | `implements Target` |
| `inheritance` (interface → interface) | Hollow triangle at target | `extends Target` | `extends Target` |
| `composition` (single) | Filled diamond at source | `private final Target field;` + ctor init | `private readonly field: Target;` + ctor init |
| `composition` (`*` / `n` mult.) | Filled diamond at source | `private final List<Target> field;` + ctor init | `private readonly field: Target[];` + ctor init |
| `aggregation` | Hollow diamond at source | `private Target field;` (or `List<Target>`) | `private field: Target;` (or `Target[]`) |
| `association` | Open arrow at target | `private Target field;` (or `List<Target>`) | `private field: Target;` (or `Target[]`) |

## 5. Reference Architecture (GoF Patterns)

When designing or implementing a UML diagram editor / code generator:

- **Singleton** (`DiagramStore`): single source of truth for classes, relationships, selection, viewport, and undo/redo history.
- **Observer** (`Observable<T>` / `Observer<T>`): notifies canvas, inspector, status bar, and code generator on state changes.
- **Decorator** (`ConnectionRenderer` + `AssociationDecorator`, `InheritanceDecorator`, `CompositionDecorator`, `AggregationDecorator`): layers rotated edge-clipped SVG markers onto a base line renderer.
- **Chain of Responsibility** (`InheritanceHandler` → `CompositionHandler` → `AggregationHandler` → `AssociationHandler`): transforms each relationship into structured class code models before emitting Java or TypeScript.
