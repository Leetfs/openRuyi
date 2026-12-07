# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           humanlog
%define go_import_path  github.com/humanlogio/humanlog

Name:           humanlog
Version:        0.8.9
Release:        %autorelease
Summary:        Human-friendly viewer for structured log streams
License:        Apache-2.0
URL:            https://github.com/humanlogio/humanlog
#!RemoteAsset:  sha256:7eb257742d52bd292f61312414af49e85acfe3be6fc687c391fa5fbb8e9e08d4
Source0:        https://github.com/humanlogio/humanlog/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(connectrpc.com/connect)
BuildRequires:  go(connectrpc.com/cors)
BuildRequires:  go(connectrpc.com/otelconnect)
BuildRequires:  go(github.com/99designs/keyring)
BuildRequires:  go(github.com/NimbleMarkets/ntcharts)
BuildRequires:  go(github.com/aybabtme/flatjson)
BuildRequires:  go(github.com/aybabtme/rgbterm)
BuildRequires:  go(github.com/blang/semver)
BuildRequires:  go(github.com/charmbracelet/glamour)
BuildRequires:  go(github.com/charmbracelet/huh)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/charmbracelet/log)
BuildRequires:  go(github.com/charmbracelet/x/term)
BuildRequires:  go(github.com/cli/safeexec)
BuildRequires:  go(github.com/crazy3lf/colorconv)
BuildRequires:  go(github.com/fatih/color)
BuildRequires:  go(github.com/gen2brain/beeep)
BuildRequires:  go(github.com/go-logfmt/logfmt)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/humanlogio/api/go)
BuildRequires:  go(github.com/kardianos/service)
BuildRequires:  go(github.com/kr/logfmt)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/matoous/go-nanoid)
BuildRequires:  go(github.com/mattn/go-colorable)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/oklog/ulid/v2)
BuildRequires:  go(github.com/perses/perses)
BuildRequires:  go(github.com/pkg/browser)
BuildRequires:  go(github.com/prometheus/prometheus)
BuildRequires:  go(github.com/rs/cors)
BuildRequires:  go(github.com/ryanuber/go-glob)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/urfave/cli)
BuildRequires:  go(github.com/zeebo/blake3)
BuildRequires:  go(go.opentelemetry.io/auto/sdk)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/google.golang.org/grpc/otelgrpc)
BuildRequires:  go(go.opentelemetry.io/contrib/instrumentation/net/http/otelhttp)
BuildRequires:  go(go.opentelemetry.io/contrib/propagators/b3)
BuildRequires:  go(go.opentelemetry.io/contrib/propagators/ot)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetricgrpc)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace)
BuildRequires:  go(go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc)
BuildRequires:  go(go.opentelemetry.io/otel/sdk)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.opentelemetry.io/proto/otlp)
BuildRequires:  go(go.opentelemetry.io/proto/otlp/collector/profiles/v1development)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gonum.org/v1/gonum)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/yaml.v3)

%description
humanlog reads structured log streams in JSON or logfmt format from standard
input and renders them as human-friendly, colorized output.

%build
%{go_common}
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
cd %{_builddir}/go/src/%{go_import_path}
%__go build %{go_build_flags_default} \
    -ldflags "-X main.versionMajor=0 -X main.versionMinor=8 -X main.versionPatch=9 -X main.versionPrerelease= -X main.hideUnreleasedFeatures=true" \
    -o %{_builddir}/humanlog ./cmd/humanlog

%install
install -D -m 0755 %{_builddir}/humanlog %{buildroot}%{_bindir}/humanlog

%check
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
# Run unit tests across the humanlog module packages.
%__go test %{shrink:%{go_test_flags_default}} ./...

%files
%doc README.md
%license LICENSE.md
%{_bindir}/humanlog

%changelog
%autochangelog
