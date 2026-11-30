import { runDomainTool } from "./tools.logic";

describe("PinCatch business logic", () => {
  it("returns a valid result for the demo input", () => {
    const result = runDomainTool("campaign_performance", {spend:100,revenue:250,impressions:1000,clicks:100,conversions:10});
    expect(result).toBeDefined();
  });

  it("rejects invalid input", () => {
    expect(runDomainTool("campaign_performance",{spend:0,revenue:0,impressions:0,clicks:0,conversions:0})).toMatchObject({costPerClick:null,roas:null,roiPct:null});
  expect(runDomainTool("campaign_performance",{spend:100,revenue:100,impressions:10,clicks:11,conversions:1})).toThrow();
  });

  it("rejects unknown tool keys", () => {
    expect(() => runDomainTool("unknown_tool", {})).toThrow("Unknown tool.");
  });
});
