/**
 * Simple OpenAPI 3.1 Specification Generator
 * Manually constructs OpenAPI spec from existing Zod schemas
 *
 * Description PARTIELLE, écrite à la main : quelques routes seulement, pas les
 * quelque 380 de src/routes/api. Ne pas la lire comme la liste des routes.
 */

import type { OpenAPIObject } from 'openapi3-ts/oas31';

/**
 * Generate OpenAPI 3.1 specification
 */
export function generateOpenAPISpec(): OpenAPIObject {
	return {
		openapi: '3.1.0',
		info: {
			title: 'Chiphre API',
			version: '1.0.0',
			description: `
# Chiphre API Documentation

Educational mathematics platform API with comprehensive Zod validation.

## Features

- **Assessments**: séries et contrôles
- **Exercises**: Mathematical exercises with solutions
- **SRS (Spaced Repetition)**: Flashcard system with FSRS algorithm
- **Classes**: Class management for teachers

## Authentication

All endpoints require authentication via session cookies. Users must be logged in to access the API.

## Rate Limiting

- AI Chatbot: 5 requests per 15 minutes
- General API: No rate limiting currently implemented

## Error Handling

All errors follow a consistent format:

\`\`\`json
{
  "error": {
    "message": "Human-readable error message",
    "code": "ERROR_CODE",
    "details": {}
  }
}
\`\`\`

## Validation

All request bodies and query parameters are validated using Zod schemas. Invalid requests will return a 400 status code with detailed validation errors.
			`.trim(),
			contact: {
				name: 'Chiphre Team',
				url: 'https://chiph.re'
			}
		},
		servers: [
			{
				url: 'https://chiph.re',
				description: 'Production server'
			},
			{
				url: 'http://localhost:5173',
				description: 'Development server (user)'
			},
			{
				url: 'http://localhost:5175',
				description: 'Development server (Claude)'
			}
		],
		tags: [
			{
				name: 'Assessments',
				description: 'Séries et contrôles'
			},
			{
				name: 'Exercises',
				description: 'Mathematical exercise management and assignment'
			},
			{
				name: 'SRS',
				description: 'Spaced repetition system (flashcards) with FSRS algorithm'
			},
			{
				name: 'Classes',
				description: 'Class management for teachers'
			},
			{
				name: 'Errors',
				description: 'Client-side error logging'
			}
		],
		components: {
			securitySchemes: {
				cookieAuth: {
					type: 'apiKey',
					in: 'cookie',
					name: 'session',
					description: 'Session-based authentication using HTTP-only cookies'
				}
			},
			schemas: {
				Error: {
					type: 'object',
					properties: {
						error: {
							type: 'object',
							properties: {
								message: { type: 'string' },
								code: { type: 'string' },
								details: {}
							},
							required: ['message']
						}
					}
				},
				Success: {
					type: 'object',
					properties: {
						success: { type: 'boolean' },
						message: { type: 'string' }
					}
				},
				UUID: {
					type: 'string',
					format: 'uuid'
				},
				Grade: {
					type: 'string',
					enum: ['6eme', '5eme', '4eme', '3eme', '2nde', '1ere', 'Terminale']
				},
				Difficulty: {
					type: 'integer',
					enum: [1, 2, 3],
					description: '1=easy, 2=medium, 3=hard'
				}
			}
		},
		security: [
			{
				cookieAuth: []
			}
		],
		paths: {
			'/api/series': {
				post: {
					tags: ['Assessments'],
					summary: 'Enregistrer une série',
					description:
						'Enregistre le panier comme série (titre, niveau, description, 1 à 50 catégories). Prof et admin.',
					responses: {
						'201': { description: 'Série enregistrée' },
						'400': { description: 'Corps invalide' },
						'403': { description: 'Réservé aux professeurs et aux administrateurs' }
					}
				}
			},
			'/api/evaluations/assignments/{id}/start': {
				post: {
					tags: ['Assessments'],
					summary: 'Démarrer ou reprendre un contrôle assigné',
					description:
						'Destinataire : le serveur crée (ou reprend) la tentative, tire les questions et rend leur version publique (ni réponse, ni correction, ni graine). Propriétaire ou admin : aperçu (catégories).',
					responses: {
						'200': { description: 'Tentative (questions publiques) ou aperçu' },
						'403': { description: 'Date limite passée ou tentatives épuisées' },
						'404': { description: 'Contrôle introuvable, non assigné ou brouillon' }
					}
				}
			},
			'/api/evaluations/attempts/{id}/submit': {
				post: {
					tags: ['Assessments'],
					summary: 'Envoyer une tentative de contrôle',
					description:
						'Le serveur régénère les questions, corrige, applique le barème (1, ½ ou 0 point), enregistre réponses et note sur 20, et rend la correction complète.',
					responses: {
						'200': { description: 'Correction, points et note' },
						'400': { description: 'Corps invalide' },
						'404': { description: 'Tentative introuvable' },
						'409': { description: 'Tentative déjà terminée' }
					}
				}
			},
			'/api/exercises': {
				get: {
					tags: ['Exercises'],
					summary: 'List exercises',
					description: 'List exercises with filtering, search, and pagination',
					parameters: [
						{
							name: 'page',
							in: 'query',
							schema: { type: 'integer', default: 1 }
						},
						{
							name: 'limit',
							in: 'query',
							schema: { type: 'integer', default: 50, maximum: 100 }
						},
						{
							name: 'level',
							in: 'query',
							description: 'Niveau (code), ou `none` : sans niveau',
							schema: { type: 'string' }
						},
						{
							name: 'category',
							in: 'query',
							description: 'Catégorie',
							schema: { type: 'string' }
						},
						{
							name: 'source',
							in: 'query',
							description: 'Type de source (UUID), ou `none` : sans source',
							schema: { type: 'string' }
						},
						{
							name: 'search',
							in: 'query',
							schema: { type: 'string', maxLength: 200 }
						}
					],
					responses: {
						'200': {
							description: 'List of exercises'
						}
					}
				},
				post: {
					tags: ['Exercises'],
					summary: 'Create exercise',
					description: 'Create a new exercise',
					requestBody: {
						required: true,
						content: {
							'application/json': {
								schema: {
									type: 'object',
									required: ['statement_md', 'solution_md', 'difficulty'],
									properties: {
										statement_md: {
											type: 'string',
											minLength: 1,
											maxLength: 50000
										},
										solution_md: {
											type: 'string',
											minLength: 1,
											maxLength: 50000
										},
										difficulty: { $ref: '#/components/schemas/Difficulty' },
										tags: {
											type: 'array',
											items: { type: 'string' },
											maxItems: 20
										}
									}
								}
							}
						}
					},
					responses: {
						'201': {
							description: 'Exercise created successfully'
						}
					}
				}
			},
			'/api/srs/decks': {
				get: {
					tags: ['SRS'],
					summary: 'List decks',
					description: 'List all decks with optional filtering',
					parameters: [
						{
							name: 'deckType',
							in: 'query',
							schema: {
								type: 'string',
								enum: ['official', 'personal']
							}
						}
					],
					responses: {
						'200': {
							description: 'List of decks'
						}
					}
				},
				post: {
					tags: ['SRS'],
					summary: 'Create deck',
					description: 'Create a new deck',
					requestBody: {
						required: true,
						content: {
							'application/json': {
								schema: {
									type: 'object',
									required: ['name', 'deckType'],
									properties: {
										name: {
											type: 'string',
											minLength: 1,
											maxLength: 100
										},
										description: {
											type: 'string',
											maxLength: 500
										},
										deckType: {
											type: 'string',
											enum: ['official', 'personal']
										}
									}
								}
							}
						}
					},
					responses: {
						'201': {
							description: 'Deck created successfully'
						}
					}
				}
			},
			'/api/teacher/classes': {
				get: {
					tags: ['Classes'],
					summary: 'List classes',
					description: 'List all classes for the current teacher',
					responses: {
						'200': {
							description: 'List of classes'
						}
					}
				}
			},
			'/api/errors/log': {
				post: {
					tags: ['Errors'],
					summary: 'Log error',
					description: 'Log a client-side error',
					requestBody: {
						required: true,
						content: {
							'application/json': {
								schema: {
									type: 'object',
									required: ['error_type', 'message', 'url'],
									properties: {
										error_type: {
											type: 'string',
											enum: ['frontend', 'backend', 'api', 'database', 'unknown']
										},
										message: {
											type: 'string',
											maxLength: 1000
										},
										url: {
											type: 'string',
											format: 'uri',
											maxLength: 500
										},
										stack_trace: {
											type: 'string',
											maxLength: 5000
										},
										severity: {
											type: 'string',
											enum: ['low', 'medium', 'high', 'critical']
										}
									}
								}
							}
						}
					},
					responses: {
						'200': {
							description: 'Error logged successfully'
						}
					}
				}
			}
		}
	};
}
