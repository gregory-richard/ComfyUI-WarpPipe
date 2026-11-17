import { app } from "../../scripts/app.js";

const TOAST = {
  severity: "info",
  summary: "WarpPipe has moved",
  detail:
    "WarpPipe is now part of Warp Studio. Install Warp Studio from the Manager; this one won't get updates anymore.",
  life: 15000,
};

app.registerExtension({
  name: "warppipe.goodbye",
  async setup() {
    const toast = app.extensionManager?.toast;
    if (toast && typeof toast.add === "function") {
      toast.add(TOAST);
    } else {
      console.info(`${TOAST.summary}: ${TOAST.detail}`);
    }
  },
});
