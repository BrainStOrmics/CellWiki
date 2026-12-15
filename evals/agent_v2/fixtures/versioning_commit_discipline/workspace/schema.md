# CellWiki fixture schema (v3)

```yaml cellwiki-schema
schema_version: 3
pages:
  cell_type:
    path: wiki/cell_types/{id}.md
    identity: standard_name
    recommended_sections: [Definition, Markers, Notes, References]
    frontmatter:
      required:
        standard_name:
          type: string
          pattern: '^[a-z0-9_]+$'
        display_name:
          type: string
      optional:
        cl_id:
          type: string
          nullable: true
        species:
          type: list
        evidence_tier:
          type: integer
        references:
          type: list
        source_count:
          type: integer
  marker_gene:
    path: wiki/marker_genes/{id}.md
    identity: gene_symbol
    recommended_sections: [Expression, Notes, References]
    frontmatter:
      required:
        entity_type:
          type: string
          const: marker_gene
        gene_symbol:
          type: string
      optional:
        gene_name:
          type: string
        evidence_tier:
          type: integer
        sources:
          type: list
```
