makeLesson("S024", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Chỗ",
        -100
      ],
      [
        "set",
        "Lá",
        0
      ],
      [
        "set",
        "Bước",
        60
      ],
      [
        "go",
        -100,
        10
      ],
      [
        "say",
        "Ao đã sẵn"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "either",
            [
              ">",
              [
                "math",
                "abs",
                [
                  "-",
                  -40,
                  [
                    "var",
                    "Chỗ"
                  ]
                ]
              ],
              [
                "var",
                "Bước"
              ]
            ],
            [
              [
                "say",
                "Quá xa"
              ]
            ],
            [
              [
                "go",
                -40,
                10
              ],
              [
                "set",
                "Chỗ",
                -40
              ],
              [
                "add",
                "Lá",
                1
              ],
              [
                "either",
                [
                  ">",
                  [
                    "math",
                    "abs",
                    [
                      "-",
                      20,
                      [
                        "var",
                        "Chỗ"
                      ]
                    ]
                  ],
                  [
                    "var",
                    "Bước"
                  ]
                ],
                [
                  [
                    "say",
                    "Quá xa"
                  ]
                ],
                [
                  [
                    "go",
                    20,
                    10
                  ],
                  [
                    "set",
                    "Chỗ",
                    20
                  ],
                  [
                    "add",
                    "Lá",
                    1
                  ],
                  [
                    "either",
                    [
                      ">",
                      [
                        "math",
                        "abs",
                        [
                          "-",
                          80,
                          [
                            "var",
                            "Chỗ"
                          ]
                        ]
                      ],
                      [
                        "var",
                        "Bước"
                      ]
                    ],
                    [
                      [
                        "say",
                        "Quá xa"
                      ]
                    ],
                    [
                      [
                        "go",
                        80,
                        10
                      ],
                      [
                        "set",
                        "Chỗ",
                        80
                      ],
                      [
                        "add",
                        "Lá",
                        1
                      ],
                      [
                        "send",
                        "Dấu"
                      ]
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Dấu"
      ],
      [
        "say",
        "Đủ lá"
      ]
    ],
    [
      2,
      [
        "receive",
        "Dấu"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Chỗ",
    "Lá",
    "Bước"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        5
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Bước",
        50
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 80,
    "startX": -100,
    "Lá": 3,
    "Chỗ": 80,
    "say": "Đủ lá"
  },
  "hint": "Rút tầm nhảy:Đổi 60 thành 50 rồi xem Ếch còn sang lá không.",
  "positions": [
    [
      -100,
      10
    ],
    [
      150,
      -50
    ],
    [
      80,
      10
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    90
  ],
  "layers": [
    3,
    1,
    2
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ếch. Mỗi lá chỉ tới được nếu cách chỗ đứng không quá một bước 60. Đủ ba lá thì Cá báo và lá cuối giữ dấu chân.",
    "call": "Lá cuối giữ dấu chân",
    "alt": 4
  }
});
