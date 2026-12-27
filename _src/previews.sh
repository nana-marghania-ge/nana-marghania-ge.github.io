#!/bin/bash
# დოკუმენტის გვერდების პატარა სურათები ინსტრუმენტების ბარათებისთვის: img/pv-<დოკუმენტი>-<გვერდი>.webp
cd "$(dirname "$0")/.." || exit 1
for x in focus-group:1 focus-group-full:7 focus-group-full:11 questionnaire:1 questionnaire:3 honest-answers:1 swot:1 swot:2 swot:4 intervention-plan:1 feedback-form:1 feedback-form:2 feedback-method:1 summative:1 summative:3 summative:5 critical-friend:1 critical-friend:4 critical-friend:7 teacher-tips:1 parent-card:1 parent-card:2 data-summary:1 practice-card:1 reading:1 reading:2 reading:4; do
  d=${x%:*}; p=${x#*:}; pdftoppm -r 90 -f $p -l $p -png -singlefile docs/$d.pdf /tmp/pv-$d-$p && convert /tmp/pv-$d-$p.png -resize 560x -quality 78 img/pv-$d-$p.webp && rm /tmp/pv-$d-$p.png
done
