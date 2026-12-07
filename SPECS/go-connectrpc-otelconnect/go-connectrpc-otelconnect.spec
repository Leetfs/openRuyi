# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           otelconnect-go
%define go_import_path  connectrpc.com/otelconnect

Name:           go-connectrpc-otelconnect
Version:        0.10.0
Release:        %autorelease
Summary:        OpenTelemetry tracing and metrics for Connect Go servers and clients
License:        Apache-2.0
URL:            https://github.com/connectrpc/otelconnect-go
#!RemoteAsset:  sha256:58dcbdfe22cceae962dcb207ed99e5f705b9fd11a2f106e774a2fe62b5aa2950
Source0:        https://github.com/connectrpc/otelconnect-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(connectrpc.com/connect)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(connectrpc.com/otelconnect) = %{version}

Requires:       go(connectrpc.com/connect)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(google.golang.org/protobuf)

%description
Package otelconnect provides OpenTelemetry tracing and metrics interceptors for
connectrpc.com/connect servers and clients.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
