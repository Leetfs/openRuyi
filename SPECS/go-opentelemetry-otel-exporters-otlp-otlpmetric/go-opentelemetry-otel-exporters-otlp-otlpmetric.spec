# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           otlpmetric
%define go_import_path  go.opentelemetry.io/otel/exporters/otlp/otlpmetric

Name:           go-opentelemetry-otel-exporters-otlp-otlpmetric
Version:        1.46.0
Release:        %autorelease
Summary:        OTLP metric gRPC and HTTP exporters for OpenTelemetry Go
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go
#!RemoteAsset:  sha256:994e4a5ff6dc5f6f22a1aa109fb086e7ff6afefd7319b1ea53b1bd934e955d34
Source0:        https://github.com/open-telemetry/opentelemetry-go/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n opentelemetry-go-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/grpc-ecosystem/grpc-gateway/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.opentelemetry.io/proto)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)

Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc) = %{version}
Provides:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp) = %{version}

Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/grpc-ecosystem/grpc-gateway/v2)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/sdk/metric)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.opentelemetry.io/proto)
Requires:       go(google.golang.org/genproto/googleapis/rpc)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
This package provides the OpenTelemetry Protocol (OTLP) metric exporters over
gRPC and HTTP for OpenTelemetry Go.

%install
# Install only the two nested modules excluded from go-opentelemetry-otel.
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a exporters/otlp/otlpmetric/otlpmetricgrpc %{buildroot}%{go_sys_gopath}/%{go_import_path}/
cp -a exporters/otlp/otlpmetric/otlpmetrichttp %{buildroot}%{go_sys_gopath}/%{go_import_path}/
%go_generate_provides -i %{go_import_path}/otlpmetricgrpc -v %{version}
%go_generate_provides -i %{go_import_path}/otlpmetrichttp -v %{version}

%check
export GO111MODULE=off
export GOPATH=%{_builddir}/go:%{_datadir}/gocode
mkdir -p %{_builddir}/go/src/go.opentelemetry.io
cp -a . %{_builddir}/go/src/go.opentelemetry.io/otel
# Run unit tests for both OTLP metric exporter modules.
cd %{_builddir}/go/src/%{go_import_path}/otlpmetricgrpc
go test -v ./...
cd %{_builddir}/go/src/%{go_import_path}/otlpmetrichttp
go test -v ./...

%files
%doc exporters/otlp/otlpmetric/README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}/otlpmetricgrpc
%{go_sys_gopath}/%{go_import_path}/otlpmetrichttp

%changelog
%autochangelog
