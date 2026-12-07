# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           blake3
%define go_import_path  github.com/zeebo/blake3
# Exclude avo assembly code generators which are not part of the runtime library.
%define go_test_exclude_glob %{go_import_path}/avo*

Name:           go-github-zeebo-blake3
Version:        0.2.4
Release:        %autorelease
Summary:        Pure Go implementation of the BLAKE3 hash algorithm
License:        CC0-1.0
URL:            https://github.com/zeebo/blake3
#!RemoteAsset:  sha256:382191dfcc6086b8a4679b98ad365c1bfb9674cf9fe2142b049f4c82cc240d51
Source0:        https://github.com/zeebo/blake3/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(github.com/zeebo/pcg)

Provides:       go(github.com/zeebo/blake3) = %{version}

Requires:       go(github.com/klauspost/cpuid/v2)

%description
Package blake3 implements the BLAKE3 cryptographic hash function in Go with
optional SIMD acceleration and portable pure-Go fallbacks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
