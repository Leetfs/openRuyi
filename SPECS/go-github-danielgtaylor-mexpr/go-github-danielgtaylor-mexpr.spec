# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mexpr
%define go_import_path  github.com/danielgtaylor/mexpr

Name:           go-github-danielgtaylor-mexpr
Version:        1.10.1
Release:        %autorelease
Summary:        Simple expression parser and evaluator for Go
License:        MIT
URL:            https://github.com/danielgtaylor/mexpr
#!RemoteAsset:  sha256:eb90db4bb2e7c1a25dde249e0241578da37a115937c9c2b36d466d3470c66b82
Source0:        https://github.com/danielgtaylor/mexpr/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 vet rejects a non-constant format string in parser.go.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/danielgtaylor/mexpr) = %{version}

%description
mexpr provides a simple expression parser, interpreter, and AST evaluator
for Go with zero external dependencies.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
