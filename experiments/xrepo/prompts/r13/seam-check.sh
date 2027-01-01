# Every seam says between which parts it stands
nobetween=; [ ! -e "$SPEC/technical/seams.md" ] || nobetween=$(awk '/^### /{if (h && !b) print h; h = $0; b = 0} /^Between: .+ -> .+/{b = 1} END{if (h && !b) print h}' "$SPEC/technical/seams.md"); [ -z "$nobetween" ] || no "Seams without a line 'Between: part -> parts': $nobetween"
