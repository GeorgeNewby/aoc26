#!/bin/bash
source .env

if [ -x "${SESSION}" ]; then
    echo "SESSION environment variable missing"
    exit 1
fi

YEAR="${YEAR:=$(date '+%Y')}"
DAY="${DAY:=$(date '+%-d')}"

URL="https://adventofcode.com/$YEAR/day/$DAY"

FOLDER="$(printf '%02d' $DAY)"

copy_template() {
    cp -r "template" $FOLDER
}

get_input() {
    curl -s --cookie "session=$SESSION" "$URL/input" > "$FOLDER/input.txt" 
}

if test -d "$FOLDER" ; then
    echo "Day $DAY already created"
    exit 1
fi

copy_template
get_input
