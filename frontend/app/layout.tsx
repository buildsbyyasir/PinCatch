import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";
export const metadata:Metadata={title:"PinCatch | Workspace",description:"A visual content operations tool for Pinterest-style campaigns, content calendars, assets, publishing workflows, and performance notes."};
export default function RootLayout({children}:Readonly<{children:ReactNode}>){return <html lang="en"><body>{children}</body></html>}
