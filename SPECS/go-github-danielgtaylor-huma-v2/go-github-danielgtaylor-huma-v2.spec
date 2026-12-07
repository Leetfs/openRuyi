# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           huma
%define go_import_path  github.com/danielgtaylor/huma/v2

Name:           go-github-danielgtaylor-huma-v2
Version:        2.39.1
Release:        %autorelease
Summary:        REST and HTTP API framework for Go with OpenAPI 3.1 support
License:        MIT
URL:            https://github.com/danielgtaylor/huma
#!RemoteAsset:  sha256:b361961d1947248c636a7105e37d0772b5b21820879faee8e56ab570d6e2f9a2
Source0:        https://github.com/danielgtaylor/huma/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}
# Go 1.27 encoding/json reports different error messages and flush behavior on
# truncated JSON inputs than yaml_test.go expects from older Go decoders.
BuildOption(check):  -skip '^TestConvert/(unclosed_object_with_no_entries|unclosed_object_after_object_value|unclosed_empty_array|unclosed_array_after_an_element)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/danielgtaylor/shorthand/v2)
BuildRequires:  go(github.com/evanphx/json-patch/v5)
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/gin-gonic/gin)
BuildRequires:  go(github.com/go-chi/chi/v5)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/mux)
BuildRequires:  go(github.com/julienschmidt/httprouter)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/danielgtaylor/huma/v2) = %{version}

Requires:       go(github.com/danielgtaylor/shorthand/v2)
Requires:       go(github.com/evanphx/json-patch/v5)
Requires:       go(github.com/fxamacker/cbor/v2)
Requires:       go(github.com/gin-gonic/gin)
Requires:       go(github.com/go-chi/chi/v5)
Requires:       go(github.com/gorilla/mux)
Requires:       go(github.com/julienschmidt/httprouter)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)

%description
Huma is a modern, simple, fast, and flexible micro-framework for building
HTTP REST/RPC APIs in Go backed by OpenAPI 3.1 and JSON Schema.

%prep -a
# Remove optional router adapters whose third-party frameworks (fiber, echo,
# bunrouter) are not packaged in openRuyi, plus standalone examples.
rm -rf adapters/humabunrouter adapters/humaecho adapters/humafiber adapters/adapters_test.go examples

%check -p
# Keep Go 1.22+ net/http ServeMux method/path routing enabled under GO111MODULE=off.
export GODEBUG="${GODEBUG:+${GODEBUG},}httpmuxgo121=0"

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
