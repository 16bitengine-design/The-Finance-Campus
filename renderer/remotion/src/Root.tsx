import React from "react";
import { Composition } from "remotion";
import { FinanceCampusDemo } from "./scenes/FinanceCampusDemo";
import { MonochromeFinanceStory } from "./scenes/MonochromeFinanceStory";
import { ProgressiveNarratedSample } from "./scenes/ProgressiveNarratedSample";
import { PsychologicalFinanceStory } from "./scenes/PsychologicalFinanceStory";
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

export const RemotionRoot: React.FC = () => (
  <>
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
    <Composition id="FinanceCampusPsychologicalFinance" component={PsychologicalFinanceStory} durationInFrames={4500} fps={30} width={1080} height={1920}/>
    <Composition id="FinanceCampusDemo" component={FinanceCampusDemo} durationInFrames={480} fps={30} width={1080} height={1920}/>
    <Composition id="FinanceCampusMonochromeSample" component={MonochromeFinanceStory} durationInFrames={4500} fps={30} width={1080} height={1920}/>
    <Composition
      id="FinanceCampusProgressiveNarratedSample"
      component={ProgressiveNarratedSample}
      durationInFrames={4500}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{cues: [], duration: 150}}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.duration * 30)})}
    />
  </>
);
