import { useContext, useId } from "preact/hooks";

import { type GameOptions } from "../../../../types/game_options";

import { Emitter } from "../../../emitter/emitter";
import { inputPropsList } from "../input_props";
import {
  flattenInputPropsList,
  OptionsInputList,
} from "../options_input/options_input";
import { getPatternDataDict, PatternForm } from "../pattern_form/pattern_form";

import "./game_options_form.css";
import {
  default_3player_preset,
  default_4player_preset,
  riichi_3player_preset,
  riichi_4player_preset,
} from "../../../../types/game_options_presets";
import {
  getScoreLimits,
  ScoreLimitForm,
} from "../score_limit_form/score_limit_form";

function getGameOptions(
  formId: string,
  patternFormId: string,
  scoreLimitFormId: string,
) {
  const formData = new FormData(
    document.getElementById(formId) as HTMLFormElement,
  );
  const formObject = {} as GameOptions;
  for (const inputProps of flattenInputPropsList(inputPropsList)) {
    if (inputProps.type == "number") {
      formObject[inputProps.name] = Number(formData.get(inputProps.name));
    } else {
      formObject[inputProps.name] = formData.has(inputProps.name);
    }
  }
  formObject.pattern_data = getPatternDataDict(patternFormId);
  formObject.base_score_limits = getScoreLimits(scoreLimitFormId);
  return formObject;
}

export function GameOptionsForm({
  gameOptions,
  isEditable,
  can_start,
}: {
  gameOptions: GameOptions;
  isEditable: boolean;
  can_start: boolean;
}) {
  const emit = useContext(Emitter);
  const formId = useId();
  const patternFormId = useId();
  const scoreLimitFormId = useId();

  const sendGameOptions = () => {
    emit(
      "game_options",
      getGameOptions(formId, patternFormId, scoreLimitFormId),
    );
  };
  const addNewScoreLimit = () => {
    const gameOptions = getGameOptions(formId, patternFormId, scoreLimitFormId);
    gameOptions.base_score_limits.push({ han: 0, score: 0 });
    emit("game_options", gameOptions);
  };
  const removeScoreLimit = (index: number) => {
    const gameOptions = getGameOptions(formId, patternFormId, scoreLimitFormId);
    gameOptions.base_score_limits.splice(index, 1);
    emit("game_options", gameOptions);
  };

  const sendDefaultPresetGameOptions = (e: Event) => {
    e.preventDefault();
    if (gameOptions.player_count == 4) {
      emit("game_options", default_4player_preset);
    } else {
      emit("game_options", default_3player_preset);
    }
  };
  const sendRiichiPresetGameOptions = (e: Event) => {
    e.preventDefault();
    if (gameOptions.player_count == 4) {
      emit("game_options", riichi_4player_preset);
    } else {
      emit("game_options", riichi_3player_preset);
    }
  };

  const saveGameOptions = (e: Event) => {
    e.preventDefault();

    const gameOptions = getGameOptions(formId, patternFormId, scoreLimitFormId);
    try {
      localStorage.setItem(
        `${gameOptions.player_count}PlayerOptions`,
        JSON.stringify(gameOptions),
      );
    } catch {}
  };

  const loadGameOptions = (e: Event) => {
    e.preventDefault();
    try {
      const loadedGameOptionsString = localStorage.getItem(
        `${gameOptions.player_count}PlayerOptions`,
      );
      if (!loadedGameOptionsString) return;
      const loadedGameOptions = JSON.parse(loadedGameOptionsString);
      if (typeof loadedGameOptions !== "object")
        throw new Error("Saved game options could not be parsed as an object!");
      if (!loadedGameOptions) throw new Error("Saved game options is null!");
      if (loadedGameOptions.player_count !== gameOptions.player_count)
        throw new Error("Saved game has incorrect player count!");
      emit("game_options", loadedGameOptions);
    } catch (e) {
      console.error("Error loading game options!", e);
    }
  };

  const onSubmit = (e: SubmitEvent) => {
    e.preventDefault();
    emit("start_game");
  };

  return (
    <div class="option_controls game_option_controls">
      {isEditable ? (
        <div class="presets">
          <button type="button" onClick={sendDefaultPresetGameOptions}>
            Use default preset
          </button>
          <button type="button" onClick={sendRiichiPresetGameOptions}>
            Use riichi preset
          </button>
          <button type="button" onClick={saveGameOptions}>
            Save options
          </button>
          <button type="button" onClick={loadGameOptions}>
            Load options
          </button>
        </div>
      ) : (
        <></>
      )}
      <form id={formId} onSubmit={onSubmit} hidden />
      <form id={patternFormId} onSubmit={onSubmit} hidden />
      <div class="options game_options">
        <OptionsInputList
          inputPropsList={inputPropsList}
          options={gameOptions}
          isEditable={isEditable}
          formId={formId}
          setOptions={sendGameOptions}
        />
        <ScoreLimitForm
          scoreLimits={gameOptions.base_score_limits}
          scoreLimitFormId={scoreLimitFormId}
          isEditable={isEditable}
          addNewScoreLimit={addNewScoreLimit}
          removeScoreLimit={removeScoreLimit}
          sendGameOptions={sendGameOptions}
          onSubmit={onSubmit}
        />
        <PatternForm
          patternValues={gameOptions.pattern_data}
          patternFormId={patternFormId}
          isEditable={isEditable}
          sendGameOptions={sendGameOptions}
        />
      </div>
      <button
        type="submit"
        class="start_game"
        form={formId}
        disabled={!(isEditable && can_start)}
      >
        Start game
      </button>
    </div>
  );
}
