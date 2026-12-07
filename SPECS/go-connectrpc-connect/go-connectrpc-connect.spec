# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           connect-go
%define go_import_path  connectrpc.com/connect
# Conformance and example subpackages require unpackaged external conformance and validation tools.
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/internal/conformance*
    %{go_import_path}/internal/example*
}

Name:           go-connectrpc-connect
Version:        1.21.1
Release:        %autorelease
Summary:        Slim RPC framework built on Protocol Buffers and net/http
License:        Apache-2.0
URL:            https://github.com/connectrpc/connect-go
#!RemoteAsset:  sha256:b982cb52291db75e97bcd90d8d36d0d0c3cc5914b64e868cfa66db7d4939c9ad
Source0:        https://github.com/connectrpc/connect-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 net/http2 handles panics over in-memory pipes differently than TestWithRecover expects.
BuildOption(check):  -skip '^TestWithRecover$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(connectrpc.com/connect) = %{version}

Requires:       go(github.com/google/go-cmp)
Requires:       go(google.golang.org/protobuf)

%description
Connect is a slim Go library for building browser and gRPC-compatible HTTP APIs
using Protocol Buffers and the standard net/http library, supporting the
Connect, gRPC, and gRPC-Web protocols.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
