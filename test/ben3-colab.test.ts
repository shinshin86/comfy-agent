import { promises as fs } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { buildPresetTemplate } from "../src/cli/import.js";
import { buildColabSuggestPayload, loadColabCatalogFile } from "../src/colab/catalog.js";
import { PresetSchema } from "../src/preset/schema.js";
import { normalizeWorkflow } from "../src/workflow/normalize.js";

const kitDir = path.join(process.cwd(), "scripts/colab/ben3");
const name = "ben3_remove_background";

describe("BEN3 Colab kit", () => {
  it("is the first suggestion for background removal, named or not", async () => {
    const catalog = await loadColabCatalogFile("scripts/colab/catalog.yaml");
    const first = (goal: string) => buildColabSuggestPayload(catalog, { goal }).suggestions[0].kit;
    expect(first("BEN3 で背景除去")).toBe("ben3");
    expect(first("背景除去")).toBe("ben3");
  });

  it("uploads the image, saves RGBA directly, and loads the pinned weights", async () => {
    const graph = normalizeWorkflow(
      JSON.parse(await fs.readFile(path.join(kitDir, `${name}.json`), "utf8")),
    );
    const preset = PresetSchema.parse(buildPresetTemplate(name, `${name}.json`, graph, null));
    expect(Object.keys(preset.uploads ?? {})).toEqual(["image"]);
    expect(Object.keys(preset.parameters ?? {})).toEqual(
      expect.arrayContaining(["2_image_size", "3_background", "3_custom_color_hex"]),
    );
    expect(graph["3"].inputs).toMatchObject({ background: "transparent", invert_mask: false });
    expect(graph["4"].inputs.images).toEqual(["3", 0]);

    const setup = await fs.readFile(path.join(kitDir, "01_setup.py"), "utf8");
    expect(setup).toContain(`MODEL_NAME = "${String(graph["2"].inputs.model_name)}"`);
  });
});
