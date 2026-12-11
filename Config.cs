using System;
using System.Collections.Generic;
using System.Linq;

namespace growagardenpresets;

public static class BuildInfo
{
    public const string Version = "ws6e-1ff1bc";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// axnp-b526
