"""04 Arrays, structs, maps & JSON (5 problems).  Run:  ./run.ps1 04_complex_types.py [name]
Each function's docstring is its problem statement.  Spark 4 = ANSI mode ON: a failing cast RAISES instead of returning NULL.
"""
from pyspark.sql import functions as F  # noqa: F401

from harness_spark import P, case, run


def explode_tags(df):
    """Explode Tags · Medium
    Input. `posts(id long, tags array<string>)`
    Output. `id`, `tag` — one row per tag.
    Task. Posts with NULL or an empty tag list still appear once, with `tag` NULL.
    Example. `(1,["a","b"])` → `(1,"a")`, `(1,"b")`; `(2,[])` → `(2,NULL)`; `(3,NULL)` → `(3,NULL)`.
    """
    raise NotImplementedError


def tag_summary(df):
    """Tag Summary · Medium
    Input. `tag_events(post_id long, tag string)` (the same tag may repeat for a post)
    Output. `post_id`, `tags` (sorted array of distinct tags), `n_tags` (its size)
    Example. post 1 has tags b, a, a → `(1, ["a","b"], 2)`.
    """
    raise NotImplementedError


def parse_json_events(df):
    """Parse JSON Events · Hard
    Input. `raw(id long, payload string)` where payload looks like
        `{"user":"u1","amount":12.5,"items":[{"sku":"A","qty":2},{"sku":"B","qty":1}]}`
    Output. `id`, `user`, `amount`, `total_qty` (sum of `qty` over all items; 0 when `items` is an
        empty list)
    Task. If the payload isn't valid JSON, `user`, `amount` and `total_qty` are all NULL (the row
        stays).
    Example. the payload above → `(1,"u1",12.5,3)`; `"not json"` → `(3,NULL,NULL,NULL)`.
    """
    raise NotImplementedError


def struct_flatten(df):
    """Struct Flatten · Easy
    Input. `places(id long, addr struct<city:string, geo:struct<lat:double, lon:double>>)`
    Output. `id`, `city`, `lat`, `lon`
    """
    raise NotImplementedError


def map_lookup(df):
    """Map Lookup · Hard
    Input. `items(id long, attrs map<string,string>)`
    Output. `id`, `color`, `size_num`
    Task. `color` = `attrs['color']`, or the text `'none'` if the key is missing. `size_num` =
        `attrs['size']` as an integer, NULL if the key is missing or the value isn't a number. The
        query must not raise an error on any row.
    Example. `{"size":"x"}` → `("none", NULL)`; `{}` → `("none", NULL)`;
        `{"color":"red","size":"42"}` → `("red", 42)`.
    """
    raise NotImplementedError


def problems():
    return [
        P("explode_tags", explode_tags, [case(
            [("id long, tags array<string>", [(1, ["a", "b"]), (2, []), (3, None)])],
            (["id", "tag"], [(1, "a"), (1, "b"), (2, None), (3, None)]))]),
        P("tag_summary", tag_summary, [case(
            [("post_id long, tag string", [(1, "b"), (1, "a"), (1, "a"), (2, "z")])],
            (["post_id", "tags", "n_tags"], [(1, ["a", "b"], 2), (2, ["z"], 1)]))]),
        P("parse_json_events", parse_json_events, [case(
            [("id long, payload string",
              [(1, '{"user":"u1","amount":12.5,"items":[{"sku":"A","qty":2},{"sku":"B","qty":1}]}'),
               (2, '{"user":"u2","amount":3.0,"items":[]}'), (3, "not json")])],
            (["id", "user", "amount", "total_qty"], [(1, "u1", 12.5, 3), (2, "u2", 3.0, 0), (3, None, None, None)]))]),
        P("struct_flatten", struct_flatten, [case(
            [("id long, addr struct<city:string, geo:struct<lat:double, lon:double>>",
              [(1, ("Toronto", (43.65, -79.38))), (2, ("Houston", (29.76, -95.37)))])],
            (["id", "city", "lat", "lon"], [(1, "Toronto", 43.65, -79.38), (2, "Houston", 29.76, -95.37)]))]),
        P("map_lookup", map_lookup, [case(
            [("id long, attrs map<string,string>", [(1, {"color": "red", "size": "42"}), (2, {"size": "x"}), (3, {})])],
            (["id", "color", "size_num"], [(1, "red", 42), (2, "none", None), (3, "none", None)]))]),
    ]


if __name__ == "__main__":
    run(problems())
