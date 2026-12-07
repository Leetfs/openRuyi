# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           opentelemetry-go-contrib
%define go_import_path  go.opentelemetry.io/contrib/propagators
%define b3_path         propagators/b3
%define ot_path         propagators/ot
%define dir_b3          opentelemetry-go-contrib-propagators-b3-v%{version}
%define dir_ot          opentelemetry-go-contrib-propagators-ot-v%{version}

Name:           go-opentelemetry-contrib-propagators
Version:        1.46.0
Release:        %autorelease
Summary:        B3 and OpenTracing context propagators for OpenTelemetry Go
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go-contrib
#!RemoteAsset:  sha256:e072ca5463982b3f538a7bec55f63255d84825f9f40ed27efc002b6570ee9256
Source0:        https://github.com/open-telemetry/opentelemetry-go-contrib/archive/refs/tags/%{b3_path}/v%{version}.tar.gz#/%{_name}-propagators-b3-%{version}.tar.gz
#!RemoteAsset:  sha256:5cfbc7944070c789e52c808e0cd59254dc323f89bed333922cc3ebb29960fb4d
Source1:        https://github.com/open-telemetry/opentelemetry-go-contrib/archive/refs/tags/%{ot_path}/v%{version}.tar.gz#/%{_name}-propagators-ot-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/multierr)

Provides:       go(go.opentelemetry.io/contrib/propagators/b3) = %{version}
Provides:       go(go.opentelemetry.io/contrib/propagators/ot) = %{version}

Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/multierr)

%description
This package provides the OpenTelemetry Go contrib B3 and OpenTracing context
propagator modules.

%prep
%setup -q -c -T -a 0
%setup -q -D -T -a 1

%install
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a %{dir_b3}/%{b3_path} %{buildroot}%{go_sys_gopath}/%{go_import_path}/b3
cp -a %{dir_ot}/%{ot_path} %{buildroot}%{go_sys_gopath}/%{go_import_path}/ot
%go_generate_provides -i %{go_import_path}/b3 -v %{version}
%go_generate_provides -i %{go_import_path}/ot -v %{version}

%check
export GO111MODULE=off
export GOPATH=%{_builddir}/go:%{_datadir}/gocode
mkdir -p %{_builddir}/go/src/%{go_import_path}
cp -a %{dir_b3}/%{b3_path} %{_builddir}/go/src/%{go_import_path}/b3
cp -a %{dir_ot}/%{ot_path} %{_builddir}/go/src/%{go_import_path}/ot
# Run unit tests for both B3 and OpenTracing propagator modules.
cd %{_builddir}/go/src/%{go_import_path}/b3
go test -v ./...
cd %{_builddir}/go/src/%{go_import_path}/ot
go test -v ./...

%files
%doc %{dir_b3}/README.md
%license %{dir_b3}/LICENSE
%{go_sys_gopath}/%{go_import_path}/b3
%{go_sys_gopath}/%{go_import_path}/ot

%changelog
%autochangelog
