package main

import "fmt"

// Reconciler skeleton (learning): desired vs actual replicas.
func reconcile(desired, actual int) string {
	if actual < desired { return "scale up" }
	if actual > desired { return "scale down" }
	return "in sync"
}
func main() { fmt.Println(reconcile(3, 2)) }
