# PGN Extract GUI User Manual

PGN Extract GUI lets you use pgn-extract to work with chess games in PGN files. You can combine files, select games, remove unwanted material, check files for errors, count games, and split output into smaller files.

## Start the app

Extract the entire Windows download, open the `PgnExtractorGUI` folder, and run `PgnExtractorGUI.exe`. Keep the `_internal` folder and the other supplied files alongside the executable.

## A basic extraction

1. Under **PGN files**, select **Browse** and choose one or more input PGN files. You can instead type or paste a path and select **Add path**.
2. Under **Where should results go?**, enter an output file path or use **Choose**. For example, choose `C:\Games\selected.pgn`.
3. Open **Common filters** with **Show**, if needed, and enter the criteria you want. Leave fields blank if you don't want to filter on them.
4. Choose any desired **Output options**.
5. Select **Run pgn-extract**. The run report shows the result when processing finishes.

If you select more than one input file, the app processes them in the selected order and combines their selected games in the output. Expand **Selected files** to review the list or remove a file.

## Count games

Select the input files, then select **Count games**. The count appears beside the number of selected files. This counts the input files; it does not create an output PGN.

## Choose where results go

### One output file

Enter or choose an **Output file**. Leave **Games per output file** blank when you want a single file.

For an existing output file, choose **Append** to add games to it, or **Overwrite** to replace its contents. Do not select both. Without either option, an existing output file is not overwritten.

### Split into multiple files

Enter a positive number in **Games per output file** and choose a **Split-output folder**. For example, entering `500` produces files named `1.pgn`, `2.pgn`, and so on, with up to 500 games per file.

Split output is used **instead of** the single output file. If a single-file path is still displayed, it is ignored while splitting is selected. Files with the same generated names in the split folder can be replaced. To return to a single output file, clear **Games per output file**.

### No output file

If you leave the output file blank and do not select splitting or error checking only, the matched games are captured under **Standard output** in the run report. For a PGN file you can use elsewhere, choose an output file before running.

## Filter games

Open **Common filters** and enter the criteria you need. Multiple criteria narrow the selection. Matching follows pgn-extract's rules and depends on the information present in each game's PGN tags.

- **Player** matches a player as either White or Black. Use **White** or **Black** to specify a color.
- **Event**, **Site**, and **Round** use the corresponding game information.
- **Date / year** accepts a year or date such as `2024` or `2024.05.12`. Alternatively, use **Date from** and **Date through** for a range; do not combine the single date field with the range fields.
- **Result** selects a White win, Black win, draw, or unfinished game.
- **ECO code** selects games by opening code, for example `C42`.
- **Minimum Elo** and **Maximum Elo** filter by rating; the Elo test can match either player.

### Specific games and ranges

In **Specific games or ranges**, enter game numbers separated by commas and use a colon for a range. For example, `1:10,15,89:94` selects games 1 through 10, game 15, and games 89 through 94. Numbers must be in ascending order and ranges cannot overlap.

These numbers refer to the sequence of games that match the other selected filters. For example, if a player filter is set, `1:10` selects the first ten games matching that filter, not necessarily the first ten games in the input file.

**Start at Game** and **End with Game** instead limit the input games processed. For example, entering `101` and `200` processes that input range. **Minimum plies** and **Maximum plies** restrict game length. The ending and setup checkboxes select games with the indicated characteristics.

## Output options

- **Variations**: keep all variations, select **Main line only**, or select **Remove variations**.
- **Line width**: set the approximate width of lines in the output, or leave it blank for the default.
- **Remove duplicate games**, **Remove comments**, and **Remove NAGs** remove those items from the output.
- **Include tag pairs** keeps PGN tags such as player and event information in the output.
- **Include FEN comments** adds position information as comments.
- **Add/use ECO classification** uses the bundled opening reference to classify games.

Chess960 games are supported by pgn-extract when identified in the PGN with the appropriate variant tag.

## Check PGN files for errors

Select the input files, check **Check PGN errors only**, and select **Run pgn-extract**. Review **Standard error** in the run report. This mode checks the input; it does not create a PGN output file or split files.

## Run report

The report shows whether the run is still running, succeeded, failed, or was canceled. Expand its sections to see:

- **Command used**: the pgn-extract command generated for the run.
- **Standard output**: output sent to the report, including games when no output file was chosen.
- **Standard error**: messages and errors from pgn-extract.

If the report shows **Running**, wait for it to finish before judging the final result. You can select **Cancel run** to stop an active run.

## Presets and reset

To save the current form settings, enter a name under **Presets** and select **Save**. Select **Load** beside a saved preset to restore its settings. **Delete** removes one preset; **Clear All Presets** removes all saved presets after confirmation.

**Reset to Defaults** clears the current form and returns its controls to their defaults. It does not delete your PGN files, saved presets, or run history.

## Troubleshooting

- **No file with the name I entered:** Check whether **Games per output file** is set. If it is, look for numbered PGN files in the split-output folder instead. Also check whether error-checking-only mode is selected.
- **No output shown while the run is active:** The run may still be processing. Wait for its final status and check the chosen output destination and **Standard error**.
- **Output is empty or has fewer games than expected:** Review the selected filters, game ranges, and input files. Clear unwanted criteria or use **Reset to Defaults**, then try again.
- **An existing file was not replaced:** Select **Overwrite** for a single output file, or choose a different output name.
- **A file or folder cannot be accessed:** Check that the path exists and is accessible, including any network share, and review the error message in the run report.
