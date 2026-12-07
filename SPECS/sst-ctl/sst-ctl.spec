# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goresctrl
%define go_import_path  github.com/intel/goresctrl

%ifarch x86_64
# Some tests need Intel SST hardware or writable cgroup filesystems.
%define go_test_ignore_failure 1
%else
# The SST command and package target Intel x86_64 hardware. Other architectures
# build and test the remaining goresctrl packages.
%define go_test_exclude %{shrink:
    %{go_import_path}/cmd/sst
    %{go_import_path}/cmd/sst-ctl
    %{go_import_path}/pkg/sst
}
%endif

Name:           sst-ctl
Version:        0.14.0
Release:        %autorelease
Summary:        Command-line utility for managing Intel Speed Select Technology
License:        Apache-2.0
URL:            https://github.com/intel/goresctrl
#!RemoteAsset:  sha256:fc477b1a43062d5eb0479636fffad4f7c5445b039d6c820bda65ce5325bbe395
Source0:        https://github.com/intel/goresctrl/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Skip real_block_devices which requires a /dev/sda node absent on non-SCSI OBS workers.
BuildOption(check):  -vet=off -skip '^TestConfigurableBlockDevices/real_block_devices$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/opencontainers/runtime-spec)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/prometheus)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/stdout/stdoutmetric)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(sigs.k8s.io/yaml)

%description
sst-ctl queries and configures Intel Speed Select Technology base-frequency,
core-power, and CLOS settings. The command is available on x86_64 systems.

%package     -n go-github-intel-goresctrl
Summary:        Go library for managing Linux resource controls
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(go.opentelemetry.io/auto/sdk)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
Requires:       go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp)
Requires:       go(go.opentelemetry.io/otel/exporters/prometheus)
Requires:       go(go.opentelemetry.io/otel/exporters/stdout/stdoutmetric)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/sdk)
Requires:       go(go.opentelemetry.io/otel/sdk/metric)
Requires:       go(golang.org/x/sys)
Requires:       go(k8s.io/apimachinery)
Requires:       go(sigs.k8s.io/yaml)

%description -n go-github-intel-goresctrl
goresctrl provides Go helpers for managing Linux resource-control filesystems.

%prep -a
%go_prep

%build -a
%ifarch x86_64
%go_common
cd %{_builddir}/go/src/%{go_import_path}
%__go build %{go_build_flags_default} -o %{_builddir}/sst-ctl ./cmd/sst-ctl
%endif

%install -a
%ifarch x86_64
install -D -m 0755 %{_builddir}/sst-ctl %{buildroot}%{_bindir}/sst-ctl
%endif

%check -a
%ifarch x86_64
%go_common
cd %{_builddir}/go/src/%{go_import_path}
# Keep compilation failures fatal when hardware-dependent tests are tolerated.
%__go test -vet=off -run '^$' ./...
%endif

%ifarch x86_64
%files
%doc README.md
%license LICENSE
%{_bindir}/sst-ctl
%endif

%files -n go-github-intel-goresctrl
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
