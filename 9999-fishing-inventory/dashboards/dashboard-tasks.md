---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Tackle tasks
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
link-related:
- '[[dashboard-charts]]'
- '[[guide-plugin-workflows]]'
---
# Tackle tasks

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Related: [[dashboard-charts|Charts]], [[guide-plugin-workflows|Plugin workflows]], [[dashboard-hook-checks|Hook and ring checks]], [[dashboard-inventory-pending|Inventory pending]].

> [!info] Needs the Tasks plugin
> Tasks live in `_private/tasks/` (gitignored). Create `_private/tasks/tackle-tasks.md` and add lines such as
> `- [ ] Re-sharpen hooks on tray 2 #hooks 📅 2027-01-15`, `- [ ] Photograph the new jigs #photo`, `- [ ] Replace split rings on topwater tray #hooks #restock`.
> Enable Tasks in Settings > Community plugins; without it the queries below show as plain text. The QuickAdd capture in [[guide-plugin-workflows]] adds a task from anywhere.

## Due or overdue

```tasks
not done
path includes _private/tasks
due before tomorrow
sort by due
```

## Hooks and rings

```tasks
not done
path includes _private/tasks
tags include #hooks
sort by due
```

## Photos and identification

```tasks
not done
path includes _private/tasks
tags include #photo
```

## Restock ideas (not a shopping list: see [[dashboard-shopping-gaps|Shopping gaps]])

```tasks
not done
path includes _private/tasks
tags include #restock
```

## Recently done

```tasks
done
path includes _private/tasks
sort by done reverse
limit 15
```
