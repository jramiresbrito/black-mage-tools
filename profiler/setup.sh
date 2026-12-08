#!/bin/bash
# Gets what the profiler needs and compiles it. Java 17. OWL_JAR is tools/owl.jar of a clone of SimonSchubert/omarchy-widgets,
# which is looked for beside this repository.
cd "$(dirname "$0")" && mkdir -p lib
OWL_JAR=$(realpath "${OWL_JAR:-../../omarchy-widgets/tools/owl.jar}")
[ -s "$OWL_JAR" ] || { echo "no owl.jar: clone https://github.com/SimonSchubert/omarchy-widgets beside this repository, or set OWL_JAR"; exit 1; }
G=https://dl.google.com/android/maven2/androidx M=https://repo1.maven.org/maven2/org/jetbrains
get(){ [ -s lib/$1 ] || curl -fsSLo lib/$1 $2 || exit 1; }
get ax.jar $G/compose/runtime/runtime-desktop/1.13.0/runtime-desktop-1.13.0.jar
get collection.jar $G/collection/collection-jvm/1.4.5/collection-jvm-1.4.5.jar
get coroutines.jar $M/kotlinx/kotlinx-coroutines-core-jvm/1.9.0/kotlinx-coroutines-core-jvm-1.9.0.jar
get stdlib.jar $M/kotlin/kotlin-stdlib/2.1.0/kotlin-stdlib-2.1.0.jar
echo "$OWL_JAR:lib/ax.jar:lib/coroutines.jar:lib/collection.jar:lib/stdlib.jar" > cp.txt
javac -nowarn -cp ".:$(cat cp.txt)" *.java 2>&1 | grep -v '^Note'
ls *.class >/dev/null && echo "ready"
