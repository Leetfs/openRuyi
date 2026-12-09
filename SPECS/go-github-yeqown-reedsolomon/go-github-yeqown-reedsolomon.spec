# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           reedsolomon
%define go_import_path  github.com/yeqown/reedsolomon
%define commit_id       c5f4bc9af094852b52e593a5f964647c43028c51

Name:           go-github-yeqown-reedsolomon
Version:        1.0.0+git20261209.c5f4bc9
Release:        %autorelease
Summary:        Reed-Solomon error correction encoding library for Go
License:        MIT
URL:            https://github.com/yeqown/reedsolomon
#!RemoteAsset:  sha256:81670e32120dc5c43bf72ebd394c8532ab2c060a11842576fd4974cdcc6ce5c9
Source0:        https://github.com/yeqown/reedsolomon/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/yeqown/reedsolomon) = %{version}

%description
reedsolomon provides Reed-Solomon polynomial error correction encoding and
binary bit-stream helpers for Go QR code generation.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
