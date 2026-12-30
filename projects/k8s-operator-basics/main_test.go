package main

import "testing"

func TestReconcile(t *testing.T) { if reconcile(3,2) != "scale up" { t.Fatal("expected scale up") } }
