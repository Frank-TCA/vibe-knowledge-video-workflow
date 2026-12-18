#!/usr/bin/env python3
"""Validate a beatgrid.json file for the Vibe Knowledge Video Workflow.

Checks: BPM / time signature / bar length, strictly increasing beats,
downbeats listed individually with timecode, downbeats coincide with beats,
and optional energy_peaks / sections structure. Uses only the standard library.

Usage:
    python scripts/check_beatgrid.py path/to/beatgrid.json
"""
import argparse
import json
import re
import sys

TC_RE = re.compile(r"^[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}$")
TS_RE = re.compile(r"^[0-9]+/[0-9]+$")


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(data):
    errs = []
    warnings = []
    if not isinstance(data, dict):
        return ["Top-level JSON must be an object."], warnings

    bpm = data.get("bpm")
    if not is_num(bpm) or bpm <= 0:
        errs.append("bpm must be a positive number (BPM = beats per minute).")
        bpm = None

    ts = data.get("time_signature")
    if not isinstance(ts, str) or not TS_RE.match(ts):
        errs.append("time_signature must look like '4/4', '3/4', '6/8' ...")
        ts = None

    bpb = data.get("beats_per_bar")
    if not isinstance(bpb, int) or isinstance(bpb, bool) or bpb < 1:
        errs.append("beats_per_bar must be an integer >= 1.")
        bpb = None

    bar_len = data.get("bar_length_sec")
    if not is_num(bar_len) or bar_len <= 0:
        errs.append("bar_length_sec must be a positive number.")
        bar_len = None
    elif bpm and bpb:
        expected = 60.0 / bpm * bpb
        if abs(bar_len - expected) > max(0.02, expected * 0.03):
            errs.append(
                "bar_length_sec (%.4f) does not match 60/bpm*beats_per_bar (%.4f)."
                % (bar_len, expected)
            )

    duration = data.get("duration_sec")
    if duration is not None and (not is_num(duration) or duration <= 0):
        errs.append("duration_sec, if given, must be a positive number.")
        duration = None

    beats = data.get("beats")
    if not isinstance(beats, list) or not beats:
        errs.append("beats must be a non-empty array of beat times in seconds.")
        beats = []
    else:
        prev = None
        for i, b in enumerate(beats):
            if not is_num(b) or b < 0:
                errs.append("beats[%d] must be a number >= 0." % i)
                continue
            if prev is not None and b <= prev:
                errs.append("beats must be strictly increasing (index %d)." % i)
            if duration is not None and b > duration + 0.02:
                errs.append("beats[%d] (%.3fs) exceeds duration_sec." % (i, b))
            prev = b

    downbeats = data.get("downbeats")
    if not isinstance(downbeats, list) or not downbeats:
        errs.append("downbeats must be a non-empty array (every downbeat listed).")
        downbeats = []
    else:
        prev_t = None
        prev_bar = None
        for i, db in enumerate(downbeats):
            if not isinstance(db, dict):
                errs.append("downbeats[%d] must be an object." % i)
                continue
            bi = db.get("bar_index")
            t = db.get("time_sec")
            tc = db.get("timecode")
            if not isinstance(bi, int) or isinstance(bi, bool) or bi < 0:
                errs.append("downbeats[%d].bar_index must be an integer >= 0." % i)
            if not is_num(t) or t < 0:
                errs.append("downbeats[%d].time_sec must be a number >= 0." % i)
                continue
            if not isinstance(tc, str) or not TC_RE.match(tc):
                errs.append("downbeats[%d].timecode must be 'HH:MM:SS.mmm'." % i)
            if prev_t is not None and t <= prev_t:
                errs.append("downbeat time_sec must be strictly increasing (index %d)." % i)
            if prev_bar is not None and db.get("bar_index", 0) <= prev_bar:
                errs.append("downbeat bar_index should be strictly increasing (index %d)." % i)
            if duration is not None and t > duration + 0.02:
                errs.append("downbeats[%d] (%.3fs) exceeds duration_sec." % (i, t))
            if beats:
                nearest = min(abs(t - b) for b in beats if is_num(b))
                if nearest > 0.03:
                    errs.append("downbeats[%d].time_sec (%.3fs) is not aligned with any beat (±0.03s)." % (i, t))
            if bar_len is not None and prev_t is not None:
                gap = t - prev_t
                if abs(gap - bar_len) > max(0.05, bar_len * 0.06):
                    warnings.append(
                        "downbeats[%d] gap %.3fs differs from bar_length_sec %.3fs; verify meter/analysis."
                        % (i, gap, bar_len)
                    )
            prev_t = t
            prev_bar = bi

    eps = data.get("energy_peaks", [])
    if eps is not None:
        if not isinstance(eps, list):
            errs.append("energy_peaks, if present, must be an array.")
        else:
            for i, ep in enumerate(eps):
                if not isinstance(ep, dict) or not is_num(ep.get("time_sec")):
                    errs.append("energy_peaks[%d].time_sec must be a number." % i)

    sections = data.get("sections", [])
    if sections is not None:
        if not isinstance(sections, list):
            errs.append("sections, if present, must be an array.")
        else:
            for i, sec in enumerate(sections):
                if not isinstance(sec, dict) or not isinstance(sec.get("name"), str):
                    errs.append("sections[%d].name is required." % i)
    return errs, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="path to beatgrid.json")
    args = ap.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig") as f:
            data = json.load(f)
    except Exception as exc:
        print("ERROR: cannot read JSON: %s" % exc, file=sys.stderr)
        return 2
    errs, warnings = validate(data)
    if warnings:
        for w in warnings:
            print("WARN: " + w)
    if errs:
        for e in errs:
            print("ERROR: " + e, file=sys.stderr)
        print("FAILED: %d error(s)" % len(errs), file=sys.stderr)
        return 1
    print(
        "OK: bpm=%s time_signature=%s beats=%d downbeats=%d downbeat_interval~%.3fs"
        % (data.get("bpm"), data.get("time_signature"), len(data.get("beats", [])),
           len(data.get("downbeats", [])), data.get("bar_length_sec"))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
