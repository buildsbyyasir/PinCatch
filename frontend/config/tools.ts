export const tools = [
  {
    key: "pin_url_check",
    name: "Validate a Pinterest Pin URL",
    description: "Validate a Pin URL before looking it up with an authorized Pinterest account. This does not bypass privacy or download controls.",
    fields: [
      { key: "pinUrl", label: "Pinterest Pin URL", type: "text", default: "https://www.pinterest.com/pin/123456789012345678/" },
      { key: "authorizedUse", label: "I own this Pin or have permission to save it", type: "boolean", default: true }
    ]
  }
] as const;
