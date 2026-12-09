# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           api
%define go_import_path  github.com/humanlogio/api/go
%define commit_id       306aa1742502e4482263e6f362b3e1686931b30b

Name:           go-github-humanlogio-api
Version:        0+git20261209.306aa17
Release:        %autorelease
Summary:        Generated Go API bindings for humanlog
License:        MIT
URL:            https://github.com/humanlogio/api
#!RemoteAsset:  sha256:61fa84c62141ccd66c9278eeb847950453cac8e8c75b6d2fec6b1885b1479fc1
Source0:        https://github.com/humanlogio/api/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(buf.build/gen/go/bufbuild/protovalidate/protocolbuffers/go)
BuildRequires:  go(connectrpc.com/connect)
BuildRequires:  go(github.com/blang/semver)
BuildRequires:  go(github.com/cespare/xxhash)
BuildRequires:  go(github.com/oklog/ulid/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/proto)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(github.com/humanlogio/api/go) = %{version}

Requires:       go(buf.build/gen/go/bufbuild/protovalidate/protocolbuffers/go)
Requires:       go(connectrpc.com/connect)
Requires:       go(github.com/blang/semver)
Requires:       go(github.com/cespare/xxhash)
Requires:       go(github.com/oklog/ulid/v2)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/proto)
Requires:       go(google.golang.org/protobuf)

%description
This package provides the generated Protocol Buffer and Connect RPC Go bindings
from the humanlog API repository.

%install
pushd go
%buildsystem_golangmodules_install
popd

%check
pushd go
# Run upstream unit tests for the nested github.com/humanlogio/api/go module.
%buildsystem_golangmodules_check
popd

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
