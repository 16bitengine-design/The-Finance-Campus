import React from "react";
import { Composition } from "remotion";
import { FinanceCampusDemo } from "./scenes/FinanceCampusDemo";
import { MonochromeFinanceStory } from "./scenes/MonochromeFinanceStory";
import { ProgressiveNarratedSample } from "./scenes/ProgressiveNarratedSample";
import { PsychologicalFinanceStory } from "./scenes/PsychologicalFinanceStory";
import { NarratedProduction } from "./scenes/NarratedProduction";

type ProductionProps = { manifest: any; audioSrc: string };
const emptyProductionProps: ProductionProps = {
  manifest: { fps: 30, width: 1080, height: 1920, coordinate_width: 1000, coordinate_height: 1778, duration_frames: 1, scenes: [], captions: [] },
  audioSrc: "production/narration.wav",
};

export const RemotionRoot: React.FC = () => (
  <>
    <Composition<ProductionProps>\n      id="FinanceCampusNarratedProduction"\n      component={NarratedProduction}\n      durationInFrames={1}\n      fps={30}\n      width={1080}\n      height={1920}\n      defaultProps={emptyProductionProps}\n      calculateMetadata={({ props }) => ({\n        durationInFrames: props.manifest.duration_frames,\n        fps: props.manifest.fps,\n        width: props.manifest.width,\n        height: props.manifest.height,\n      })}\n    />\n    <Composition id="FinanceCampusPsychologicalFinance" component={PsychologicalFinanceStory} durationInFrames={4500} fps={30} width={1080} height={1920}/>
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
