/** Public surface of the shell for feature modules (`src/<feature>/register.ts(x)`). */
export {
  registerPanel,
  registerToolbarItem,
  registerView,
  type PanelRegistration,
  type PanelSide,
  type ToolbarItemRegistration,
  type Unregister,
  type ViewRegistration,
} from "./registry";
export { useCanvas, type CanvasContextValue, type SaveState } from "./context";
export { registerAssetResolver, type AssetResolver } from "../preview/assets";
