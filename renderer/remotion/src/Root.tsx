import React from "react";
import { Composition } from "remotion";
import { NarratedProduction } from "./scenes/NarratedProduction";

type ProductionProps = React.ComponentProps<typeof NarratedProduction>;

const emptyProductionProps: ProductionProps = {
  manifest: {
    schema_version: 1,
    fps: 30,
    width: 1080,
    height: 1920,
    duration_frames: 1,
    coordinate_width: 1000,
    coordinate_height: 1778,
    scenes: [],
    captions: [],
  },
  audioSrc: "production/narration.wav",
};

/** The single production composition. Experimental/retired visual systems are
 * intentionally not registered as alternate production compositions. */
export const RemotionRoot: React.FC = () => (
  <Composition
    id="FinanceCampusNarratedProduction"
    component={NarratedProduction}
    durationInFrames={1}
    fps={30}
    width={1080}
    height={1920}
    defaultProps={emptyProductionProps}
    calculateMetadata={({ props }) => ({
      durationInFrames: props.manifest.duration_frames,
      fps: props.manifest.fps,
      width: props.manifest.width,
      height: props.manifest.height,
    })}
  />
);
