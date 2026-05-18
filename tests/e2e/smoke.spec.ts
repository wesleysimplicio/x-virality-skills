import { expect, test } from "@playwright/test";
import path from "node:path";

test("preview page renders repository highlights", async ({ page }) => {
  const previewPath = path.resolve(__dirname, "../../site/index.html");
  await page.goto(`file://${previewPath}`);

  await expect(page.getByRole("heading", { level: 1, name: "X Virality Skills" })).toBeVisible();
  await expect(page.getByText("Standalone AI Skill Repo")).toBeVisible();
  await expect(page.getByRole("img", { name: /Hero artwork/i })).toBeVisible();
  await expect(page.getByRole("img", { name: /Pipeline illustration/i })).toBeVisible();
  await expect(page.getByText("llm-project-mapper")).toBeVisible();
});
