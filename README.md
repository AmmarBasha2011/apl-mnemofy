# مكتبة mnemofy للغة APL

مكتبة mnemofy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mnemofy`.

## التثبيت

```
عمار مكتبة تحميل mnemofy
```

أو من داخل مشروعك:

```apl
استورد mnemofy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mnemofy`، فلازم تكون متسطبة:

```
pip install mnemofy
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 133، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `منيموفي_ارتيفاكتس_ASR_ينجين_معلومات` | `mnemofy.artifacts.ASREngineInfo` | دالة |
| `منيموفي_ارتيفاكتس_LLM_ينجين_معلومات` | `mnemofy.artifacts.LLMEngineInfo` | دالة |
| `منيموفي_ارتيفاكتس_إنشاء_ارتيفاكت_مانيفيست` | `mnemofy.artifacts.create_artifact_manifest` | دالة |
| `منيموفي_ارتيفاكتس_إنشاء_بروسيسينج_ميتاداتا` | `mnemofy.artifacts.create_processing_metadata` | دالة |
| `منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست` | `mnemofy.artifacts.ArtifactManifest` | دالة |
| `منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_أضف_ارتيفاكت` | `mnemofy.artifacts.ArtifactManifest.add_artifact` | دالة |
| `منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_إلى_جسون` | `mnemofy.artifacts.ArtifactManifest.to_json` | دالة |
| `منيموفي_ارتيفاكتس_ارتيفاكت_مانيفيست_إلى_قاموس` | `mnemofy.artifacts.ArtifactManifest.to_dict` | دالة |
| `منيموفي_ارتيفاكتس_ارتيفاكت_معلومات` | `mnemofy.artifacts.ArtifactInfo` | دالة |
| `منيموفي_ارتيفاكتس_بروسيسينج_إعداد` | `mnemofy.artifacts.ProcessingConfig` | دالة |
| `منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا` | `mnemofy.artifacts.ProcessingMetadata` | دالة |
| `منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا_إلى_جسون` | `mnemofy.artifacts.ProcessingMetadata.to_json` | دالة |
| `منيموفي_ارتيفاكتس_بروسيسينج_ميتاداتا_إلى_قاموس` | `mnemofy.artifacts.ProcessingMetadata.to_dict` | دالة |
| `منيموفي_اناليسيس_اناليز_ارتيفاكتس_مانيفيست` | `mnemofy.analysis.analyze_artifacts_manifest` | دالة |
| `منيموفي_اناليسيس_اناليز_بروسيسينج_ميتاداتا` | `mnemofy.analysis.analyze_processing_metadata` | دالة |
| `منيموفي_اناليسيس_اناليز_موديل_بيرفورمانك` | `mnemofy.analysis.analyze_model_performance` | دالة |
| `منيموفي_اناليسيس_جد_بيست_موديل` | `mnemofy.analysis.find_best_model` | دالة |
| `منيموفي_اناليسيس_حمّل_شغّل_هيستوري` | `mnemofy.analysis.load_run_history` | دالة |
| `منيموفي_اناليسيس_ديسبلي_شغّل_كومباريسون` | `mnemofy.analysis.display_run_comparison` | دالة |
| `منيموفي_اناليسيس_شو_ريكومينداتيونس` | `mnemofy.analysis.show_recommendations` | دالة |
| `منيموفي_اناليسيس_كالكولات_بروسيسينج_كوست` | `mnemofy.analysis.calculate_processing_cost` | دالة |
| `منيموفي_اناليسيس_كومبار_ترانسكريبت_ميتاداتا` | `mnemofy.analysis.compare_transcript_metadata` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير` | `mnemofy.output_manager.OutputManager` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ارتيفاكتس_مانيفيست_مسار` | `mnemofy.output_manager.OutputManager.get_artifacts_manifest_path` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_اوديو_مسار` | `mnemofy.output_manager.OutputManager.get_audio_path` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ترانسكريبت_باثس` | `mnemofy.output_manager.OutputManager.get_transcript_paths` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_تشانجيس_سجل_مسار` | `mnemofy.output_manager.OutputManager.get_changes_log_path` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_موديل_اوار_ترانسكريبت_باثس` | `mnemofy.output_manager.OutputManager.get_model_aware_transcript_paths` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_ميتاداتا_مسار` | `mnemofy.output_manager.OutputManager.get_metadata_path` | دالة |
| `منيموفي_اوتبوت_ماناجير_اوتبوت_ماناجير_جلب_نوتيس_مسار` | `mnemofy.output_manager.OutputManager.get_notes_path` | دالة |
| `منيموفي_اوديو_اوديو_يكستراكتور` | `mnemofy.audio.AudioExtractor` | دالة |
| `منيموفي_اوديو_اوديو_يكستراكتور_هل_سوبورتيد` | `mnemofy.audio.AudioExtractor.is_supported` | دالة |
| `منيموفي_اوديو_اوديو_يكستراكتور_يكستراكت_اوديو` | `mnemofy.audio.AudioExtractor.extract_audio` | دالة |
| `منيموفي_بيبيلين_بيبيلين_إعداد` | `mnemofy.pipeline.PipelineConfig` | دالة |
| `منيموفي_بيبيلين_بيبيلين_كونتيكست` | `mnemofy.pipeline.PipelineContext` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين` | `mnemofy.pipeline.TranscribePipeline` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_اكتب_ترانسكريبتس` | `mnemofy.pipeline.TranscribePipeline.write_transcripts` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_اكتب_ميتاداتا_اند_مانيفيست` | `mnemofy.pipeline.TranscribePipeline.write_metadata_and_manifest` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_جينيرات_نوتيس` | `mnemofy.pipeline.TranscribePipeline.generate_notes` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_حمّل_ور_ترانسكريب` | `mnemofy.pipeline.TranscribePipeline.load_or_transcribe` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_ديتيكت_ميتينج_نوع` | `mnemofy.pipeline.TranscribePipeline.detect_meeting_type` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_سيليكت_موديل` | `mnemofy.pipeline.TranscribePipeline.select_model` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_شغّل` | `mnemofy.pipeline.TranscribePipeline.run` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_كلينوب_اند_سوماري` | `mnemofy.pipeline.TranscribePipeline.cleanup_and_summary` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_نورماليز_اند_ريبير` | `mnemofy.pipeline.TranscribePipeline.normalize_and_repair` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_يكستراكت_اوديو` | `mnemofy.pipeline.TranscribePipeline.extract_audio` | دالة |
| `منيموفي_بيبيلين_ترانسكريب_بيبيلين_ينيت_لم_ينجين` | `mnemofy.pipeline.TranscribePipeline.init_llm_engine` | دالة |
| `منيموفي_بيبيلين_فورمات_تشانجيس_سجل` | `mnemofy.pipeline.format_changes_log` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبت_تشانج` | `mnemofy.transcriber.TranscriptChange` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير` | `mnemofy.transcriber.Transcriber` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير_ترانسكريب` | `mnemofy.transcriber.Transcriber.transcribe` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير_جلب_سيجمينتس` | `mnemofy.transcriber.Transcriber.get_segments` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير_جلب_فول_نص` | `mnemofy.transcriber.Transcriber.get_full_text` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير_ريبير_ترانسكريبت` | `mnemofy.transcriber.Transcriber.repair_transcript` | دالة |
| `منيموفي_ترانسكريبير_ترانسكريبير_نورماليز_ترانسكريبت` | `mnemofy.transcriber.Transcriber.normalize_transcript` | دالة |
| `منيموفي_ترانسكريبير_نورماليزاتيون_نتيجة` | `mnemofy.transcriber.NormalizationResult` | دالة |
| `منيموفي_توي_موديل_مينو_موديل_مينو` | `mnemofy.tui.model_menu.ModelMenu` | دالة |
| `منيموفي_توي_موديل_مينو_موديل_مينو_شو` | `mnemofy.tui.model_menu.ModelMenu.show` | دالة |
| `منيموفي_توي_موديل_مينو_هل_ينتيراكتيف_ينفيرونمينت` | `mnemofy.tui.model_menu.is_interactive_environment` | دالة |
| `منيموفي_توي_ميتينج_نوع_مينو_سيليكت_ميتينج_نوع` | `mnemofy.tui.meeting_type_menu.select_meeting_type` | دالة |
| `منيموفي_توي_ميتينج_نوع_مينو_ميتينج_نوع_مينو` | `mnemofy.tui.meeting_type_menu.MeetingTypeMenu` | دالة |
| `منيموفي_توي_ميتينج_نوع_مينو_ميتينج_نوع_مينو_شو` | `mnemofy.tui.meeting_type_menu.MeetingTypeMenu.show` | دالة |
| `منيموفي_ريساورسيس_جلب_جبو_معلومات` | `mnemofy.resources.get_gpu_info` | دالة |
| `منيموفي_ريساورسيس_جلب_كبو_معلومات` | `mnemofy.resources.get_cpu_info` | دالة |
| `منيموفي_ريساورسيس_جلب_ميموري_معلومات` | `mnemofy.resources.get_memory_info` | دالة |
| `منيموفي_ريساورسيس_ديتيكت_سيستيم_ريساورسيس` | `mnemofy.resources.detect_system_resources` | دالة |
| `منيموفي_ريساورسيس_سيستيم_ريساورسيس` | `mnemofy.resources.SystemResources` | دالة |
| `منيموفي_فورماتيرس_ترانسكريبت_فورماتير` | `mnemofy.formatters.TranscriptFormatter` | دالة |
| `منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_تكست` | `mnemofy.formatters.TranscriptFormatter.to_txt` | دالة |
| `منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_جسون` | `mnemofy.formatters.TranscriptFormatter.to_json` | دالة |
| `منيموفي_فورماتيرس_ترانسكريبت_فورماتير_إلى_سرت` | `mnemofy.formatters.TranscriptFormatter.to_srt` | دالة |
| `منيموفي_فورماتيرس_ثوانٍ_إلى_همس` | `mnemofy.formatters.seconds_to_hms` | دالة |
| `منيموفي_فورماتيرس_فاليدات_سيجمينت` | `mnemofy.formatters.validate_segment` | دالة |
| `منيموفي_كلاسيفير_ترانسكريبت_ريفيرينك` | `mnemofy.classifier.TranscriptReference` | دالة |
| `منيموفي_كلاسيفير_جراونديد_عنصر` | `mnemofy.classifier.GroundedItem` | دالة |
| `منيموفي_كلاسيفير_كلاسيفيكاتيون_نتيجة` | `mnemofy.classifier.ClassificationResult` | دالة |
| `منيموفي_كلاسيفير_ميتينج_نوع` | `mnemofy.classifier.MeetingType` | دالة |
| `منيموفي_كلاسيفير_هيوريستيك_كلاسيفير` | `mnemofy.classifier.HeuristicClassifier` | دالة |
| `منيموفي_كلاسيفير_هيوريستيك_كلاسيفير_ديتيكت_ميتينج_نوع` | `mnemofy.classifier.HeuristicClassifier.detect_meeting_type` | دالة |
| `منيموفي_كلاسيفير_يكستراكت_هيغ_سيجنال_سيجمينتس` | `mnemofy.classifier.extract_high_signal_segments` | دالة |
| `منيموفي_كلي_اناليز_ميتاداتا` | `mnemofy.cli.analyze_metadata` | دالة |
| `منيموفي_كلي_ترانسكريب` | `mnemofy.cli.transcribe` | دالة |
| `منيموفي_كلي_فيرسيون` | `mnemofy.cli.version` | دالة |
| `منيموفي_كلي_كومبار_رونس` | `mnemofy.cli.compare_runs` | دالة |
| `منيموفي_كلي_مين` | `mnemofy.cli.main` | دالة |
| `منيموفي_لم_أساس_LLM_خطأ` | `mnemofy.llm.base.LLMError` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين` | `mnemofy.llm.base.BaseLLMEngine` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين_جلب_موديل_اسم` | `mnemofy.llm.base.BaseLLMEngine.get_model_name` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين_جينيرات_نوتيس` | `mnemofy.llm.base.BaseLLMEngine.generate_notes` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين_ريبير_ترانسكريبت` | `mnemofy.llm.base.BaseLLMEngine.repair_transcript` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين_كلاسيفي_ميتينج_نوع` | `mnemofy.llm.base.BaseLLMEngine.classify_meeting_type` | دالة |
| `منيموفي_لم_أساس_أساس_LLM_ينجين_هيلث_تشيك` | `mnemofy.llm.base.BaseLLMEngine.health_check` | دالة |
| `منيموفي_لم_إعداد_LLM_إعداد` | `mnemofy.llm.config.LLMConfig` | دالة |
| `منيموفي_لم_إعداد_إنشاء_يكسامبل_إعداد` | `mnemofy.llm.config.create_example_config` | دالة |
| `منيموفي_لم_إعداد_جلب_لم_إعداد` | `mnemofy.llm.config.get_llm_config` | دالة |
| `منيموفي_لم_إعداد_حمّل_إعداد_ملف` | `mnemofy.llm.config.load_config_file` | دالة |
| `منيموفي_لم_إعداد_حمّل_فروم_ينف` | `mnemofy.llm.config.load_from_env` | دالة |
| `منيموفي_لم_إعداد_فاليدات_ابي_مفتاح_سيكوريتي` | `mnemofy.llm.config.validate_api_key_security` | دالة |
| `منيموفي_لم_إعداد_ميرج_كونفيجس` | `mnemofy.llm.config.merge_configs` | دالة |
| `منيموفي_لم_جلب_لم_ينجين` | `mnemofy.llm.get_llm_engine` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين` | `mnemofy.llm.openai_engine.OpenAIEngine` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_جلب_موديل_اسم` | `mnemofy.llm.openai_engine.OpenAIEngine.get_model_name` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_جينيرات_نوتيس` | `mnemofy.llm.openai_engine.OpenAIEngine.generate_notes` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_ريبير_ترانسكريبت` | `mnemofy.llm.openai_engine.OpenAIEngine.repair_transcript` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_كلاسيفي_ميتينج_نوع` | `mnemofy.llm.openai_engine.OpenAIEngine.classify_meeting_type` | دالة |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_هيلث_تشيك` | `mnemofy.llm.openai_engine.OpenAIEngine.health_check` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين` | `mnemofy.llm.ollama_engine.OllamaEngine` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_جلب_موديل_اسم` | `mnemofy.llm.ollama_engine.OllamaEngine.get_model_name` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_جينيرات_نوتيس` | `mnemofy.llm.ollama_engine.OllamaEngine.generate_notes` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_ريبير_ترانسكريبت` | `mnemofy.llm.ollama_engine.OllamaEngine.repair_transcript` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_كلاسيفي_ميتينج_نوع` | `mnemofy.llm.ollama_engine.OllamaEngine.classify_meeting_type` | دالة |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_هيلث_تشيك` | `mnemofy.llm.ollama_engine.OllamaEngine.health_check` | دالة |
| `منيموفي_موديل_سيليكتور_جلب_موديل_تابل` | `mnemofy.model_selector.get_model_table` | دالة |
| `منيموفي_موديل_سيليكتور_جلب_موديل_سبيك` | `mnemofy.model_selector.get_model_spec` | دالة |
| `منيموفي_موديل_سيليكتور_ريكوميند_موديل` | `mnemofy.model_selector.recommend_model` | دالة |
| `منيموفي_موديل_سيليكتور_صفّي_كومباتيبل_موديلس` | `mnemofy.model_selector.filter_compatible_models` | دالة |
| `منيموفي_موديل_سيليكتور_قائمة_موديلس` | `mnemofy.model_selector.list_models` | دالة |
| `منيموفي_موديل_سيليكتور_موديل_سبيك` | `mnemofy.model_selector.ModelSpec` | دالة |
| `منيموفي_موديل_سيليكتور_موديل_سيليكتيون_خطأ` | `mnemofy.model_selector.ModelSelectionError` | دالة |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور` | `mnemofy.notes.BasicNotesExtractor` | دالة |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_اكتيون_عناصر` | `mnemofy.notes.BasicNotesExtractor.extract_action_items` | دالة |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_ديسيسيونس` | `mnemofy.notes.BasicNotesExtractor.extract_decisions` | دالة |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_كل` | `mnemofy.notes.BasicNotesExtractor.extract_all` | دالة |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_يكستراكت_مينتيونس` | `mnemofy.notes.BasicNotesExtractor.extract_mentions` | دالة |
| `منيموفي_نوتيس_ثوانٍ_إلى_مس` | `mnemofy.notes.seconds_to_mmss` | دالة |
| `منيموفي_نوتيس_حمّل_جينجا_تيمبلات` | `mnemofy.notes.load_jinja_template` | دالة |
| `منيموفي_نوتيس_ريندير_ميتينج_نوتيس` | `mnemofy.notes.render_meeting_notes` | دالة |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور` | `mnemofy.notes.StructuredNotesGenerator` | دالة |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_جينيرات` | `mnemofy.notes.StructuredNotesGenerator.generate` | دالة |
| `منيموفي_نوتيس_نوت_جينيراتور` | `mnemofy.notes.NoteGenerator` | دالة |
| `منيموفي_نوتيس_نوت_جينيراتور_انوتات_سيجمينتس` | `mnemofy.notes.NoteGenerator.annotate_segments` | دالة |
| `منيموفي_نوتيس_نوت_جينيراتور_جينيرات_ماركدون` | `mnemofy.notes.NoteGenerator.generate_markdown` | دالة |
| `منيموفي_نوتيس_نوتيس_نمط` | `mnemofy.notes.NotesMode` | دالة |
| `منيموفي_توي_موديل_مينو_TYPE_تشيكينج` | `mnemofy.tui.model_menu.TYPE_CHECKING` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_DEMO` | `mnemofy.classifier.MeetingType.DEMO` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_TALK` | `mnemofy.classifier.MeetingType.TALK` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_برينستورم` | `mnemofy.classifier.MeetingType.BRAINSTORM` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_بلانينج` | `mnemofy.classifier.MeetingType.PLANNING` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_ديسكوفيري` | `mnemofy.classifier.MeetingType.DISCOVERY` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_ديسيجن` | `mnemofy.classifier.MeetingType.DESIGN` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_ستاتوس` | `mnemofy.classifier.MeetingType.STATUS` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_ونيونون` | `mnemofy.classifier.MeetingType.ONEONONE` | ثابت |
| `منيموفي_كلاسيفير_ميتينج_نوع_ينسيدينت` | `mnemofy.classifier.MeetingType.INCIDENT` | ثابت |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_افتراضي_BASE_URL` | `mnemofy.llm.openai_engine.OpenAIEngine.DEFAULT_BASE_URL` | ثابت |
| `منيموفي_لم_وبيني_ينجين_افتح_AI_ينجين_افتراضي_MODEL` | `mnemofy.llm.openai_engine.OpenAIEngine.DEFAULT_MODEL` | ثابت |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_افتراضي_BASE_URL` | `mnemofy.llm.ollama_engine.OllamaEngine.DEFAULT_BASE_URL` | ثابت |
| `منيموفي_لم_ولاما_ينجين_ولاما_ينجين_افتراضي_MODEL` | `mnemofy.llm.ollama_engine.OllamaEngine.DEFAULT_MODEL` | ثابت |
| `منيموفي_موديل_سيليكتور_TYPE_تشيكينج` | `mnemofy.model_selector.TYPE_CHECKING` | ثابت |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_DATE_باتيرن` | `mnemofy.notes.BasicNotesExtractor.DATE_PATTERN` | ثابت |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_NAME_باتيرن` | `mnemofy.notes.BasicNotesExtractor.NAME_PATTERN` | ثابت |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_URL_باتيرن` | `mnemofy.notes.BasicNotesExtractor.URL_PATTERN` | ثابت |
| `منيموفي_نوتيس_باسيك_نوتيس_يكستراكتور_رقم_باتيرن` | `mnemofy.notes.BasicNotesExtractor.NUMBER_PATTERN` | ثابت |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_DATE_باتيرن` | `mnemofy.notes.StructuredNotesGenerator.DATE_PATTERN` | ثابت |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_NAME_باتيرن` | `mnemofy.notes.StructuredNotesGenerator.NAME_PATTERN` | ثابت |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_URL_باتيرن` | `mnemofy.notes.StructuredNotesGenerator.URL_PATTERN` | ثابت |
| `منيموفي_نوتيس_ستروكتوريد_نوتيس_جينيراتور_رقم_باتيرن` | `mnemofy.notes.StructuredNotesGenerator.NUMBER_PATTERN` | ثابت |
