#!/bin/zsh
set -e
usage() { print -u2 "usage: tools/sync.sh export <app repository> [languages…]\n       tools/sync.sh import <app repository> <languages/xx.xliff> [--check] [--signed-off]"; exit 2 }
REPO=${0:A:h:h}
CMD=$1; APP=${2:A}
[ -n "$CMD" ] && [ -d "$APP/scripts/l10n" ] || usage
case $CMD in
  export)
    zsh $APP/scripts/l10n/sync_repo.sh $REPO ${@:3}
    perl -pi -e 's#Localization/(glossary|style)/#$1/#g' $REPO/glossary/*.md $REPO/style/*.md
    VERSION=$(sed -n 's/^MARKETING_VERSION *= *//p' $APP/Config.xcconfig)
    COMMIT=$(git -C $APP rev-parse --short=9 HEAD)
    print "{\n  \"appVersion\": \"$VERSION\",\n  \"appCommit\": \"$COMMIT\"\n}" > $REPO/source.json
    python3 $REPO/tools/english.py
    python3 $REPO/tools/check.py ;;
  import)
    FILE=${3:?$(usage)}
    ARGS=()
    for a in ${@:4}; do
      case $a in
        --check) ARGS=(--check) ;;
        --signed-off) ARGS=(--reviewed --by human-review) ;;
        *) usage ;;
      esac
    done
    python3 $REPO/tools/check.py ${FILE:A}
    python3 $APP/scripts/l10n/xliff.py import ${FILE:A} $ARGS ;;
  *) usage ;;
esac
